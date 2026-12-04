# Quant Audit Data-Pulling Sequence

The 6-question framework in the parent SKILL.md tells you **what to assess**. This file tells you **how to pull the data** so you actually have numbers to assess. Without this recipe, audits default to "infrastructure is comprehensive" — architecture impressionism, not audit.

## When to use this

- User asks "is this any good," "what do you think," "audit the quant," "review the trading"
- Before any opinion on the trading system is delivered
- After any major change (sweep run, gate fix, deployment)
- Whenever the audit is going to produce a verdict on a venue or strategy

## The pre-flight (5 seconds)

```bash
# Confirm canonical state files exist
ls -la ~/.hermes/data/{killzone-state.json,session-orders.json,active-short.json,binance-ledger.csv,hypothesis-resolved.csv,off-kz-G1.json,off-kz-G2.json,off-kz-G3.json,off-kz-G4.json,off-kz-G5.json} 2>&1 | head -15
ls -la ~/.hermes/5m-catchup/nautilus/{cpvc_library.json,catchup_state.json} 2>&1
```

Missing files = that tier is dead. Note it and move on.

## The data-pulling sequence (5-10 min)

### 1. Signal engine stats — `hypothesis-resolved.csv`

Path: `~/.hermes/data/hypothesis-resolved.csv`

Compute:
- Total signals (rows)
- Win rate two ways: by `outcome == 'win'` AND by `return_pct > 0`
- Mean return, stdev, naive annualized Sharpe
- Average win, average loss, R:R
- Expectancy per trade

```python
import pandas as pd
df = pd.read_csv('~/.hermes/data/hypothesis-resolved.csv')
print(f"N: {len(df)}")
print(f"WR (outcome): {100*(df['outcome']=='win').mean():.1f}%")
print(f"WR (return > 0): {100*(df['return_pct']>0).mean():.1f}%")
print(f"Mean: {df['return_pct'].mean()*100:.4f}%")
print(f"Stdev: {df['return_pct'].std()*100:.4f}%")
print(f"R:R: {df[df['return_pct']>0]['return_pct'].mean() / -df[df['return_pct']<0]['return_pct'].mean():.2f}")
print(f"Expectancy: {df['return_pct'].mean():.6f}")
```

Negative Sharpe = signal engine has no edge. The downstream tiers are filtering noise.

### 2. KZ directional accuracy — `killzone-state.json`

Path: `~/.hermes/data/killzone-state.json`

Compute:
- Unique (date, session) pairs (dedupe opener + close-review rows)
- Bias distribution (long/short/watch-only/none)
- Verdicts on directional calls (read right / read wrong / mixed / pending)
- Tracked accuracy: `read right / (read right + read wrong)`

```python
import json
from collections import Counter
state = json.load(open('~/.hermes/data/killzone-state.json'))
# Dedupe by (date, session) — prefer the one with non-pending actual_move
deduped = {}
for s in state:
    key = (s.get('date'), s.get('session'))
    if key not in deduped or (s.get('actual_move') and s['actual_move'] != 'pending' and not deduped[key].get('actual_move')):
        deduped[key] = s
verdicts = Counter(s.get('verdict', 'none') for s in deduped.values())
biases = Counter(s.get('bias', 'none') for s in deduped.values())
tracked = sum(1 for s in deduped.values() if s.get('verdict') in ('read right','read wrong'))
right = sum(1 for s in deduped.values() if s.get('verdict') == 'read right')
print(f"Tracked accuracy: {100*right/tracked:.1f}%" if tracked else "no tracked calls")
```

11% tracked accuracy with 40%+ watch-only is acceptable — the conviction gate is doing real work. 11% accuracy with mostly directional calls is a problem.

### 3. HL mainnet state — direct API

The `hl-query.sh pos`/`fills` shortcuts return "query failed" silently. Use direct curl:

```bash
# Wallet (use the canonical address, NOT the agent key)
curl -s -X POST 'https://api.hyperliquid.xyz/info' \
  -H 'Content-Type: application/json' \
  -d '{"type":"clearinghouseState","user":"0xC07F4c38686f776292d73a524b1D0e7918eD9226"}'

# Recent fills (full history, no time filter)
curl -s -X POST 'https://api.hyperliquid.xyz/info' \
  -H 'Content-Type: application/json' \
  -d '{"type":"userFills","user":"0xC07F4c38686f776292d73a524b1D0e7918eD9226"}'
```

Compute from fills:
- Total fills, date range, days
- Closing trades (filter by `closedPnl != 0` or `closedPnl != null`)
- Win rate = wins / (wins + losses)
- Gross PnL, fees, net PnL
- Total notional = `sum(sz * px)`
- Return on notional

`accountValue: 0.0` and `withdrawable: 0.0` from clearinghouseState does NOT mean zero balance — unified account means spot IS perp margin. The agent key in `state/agent_key.mainnet.json` is just an authorized signer with zero balance.

### 4. CPVC gate state — `cpvc_library.json`

Path: `~/.hermes/5m-catchup/nautilus/cpvc_library.json`

For each entry, check `gate_passed: true`:
- `positive_folds` (must be ≥ 2 of 4)
- `avg_pnl` (must be > 0 — the Jul 7 gate bug check)
- `avg_sharpe`, `avg_wr`, `total_trades`

**Flag any `gate_passed: true` with `avg_pnl < 0` as a gate bug.** This is a known-bad state: folds-count cleared but the average is negative. The Sharpe is dragged up by a single good fold.

```python
import json
lib = json.load(open('~/.hermes/5m-catchup/nautilus/cpvc_library.json'))
for e in lib:
    if e.get('gate_passed') and e.get('avg_pnl', 0) < 0:
        print(f"❌ GATE BUG: {e['strategy']} passed with avg_pnl={e['avg_pnl']}")
```

### 5. Catchup loop liveness — `catchup_state.json`

Path: `~/.hermes/5m-catchup/nautilus/catchup_state.json`

- `trades: 0` after weeks of `5m-catchup-job` cron slots = loop is dead
- `updated` timestamp: if > 1 hour stale, the loop is not firing

Combine with process check: `ps aux | grep run_catchup_node`. See `trading-strategies/references/catchup-loop-diagnosis.md` for the full 9-cause diagnostic.

### 6. Off-KZ gap state — `off-kz-G*.json`

Paths: `~/.hermes/data/off-kz-G{1,2,3,4,5}.json`

Per gap:
- `result` (correct / wrong / mixed)
- `net_move` (dollar)
- `call_count` (how many times this gap has been called)

A "correct" on a paper (Binance demo) gap is not real PnL. The 994-session agent benchmark (Jun 20) found 991/994 sessions filtered as NEUTRAL — 0.1% WR for candle signals in gaps. n=2-3 "correct" results across G2/G5 are not statistically meaningful.

## Slice by venue first, then strategy, then regime

**Don't aggregate across venues.** KZ (Binance mainnet, 1 trade/session) and 5m-catchup (Binance testnet, 10+ trades/day) have different operating regimes. A combined Sharpe is meaningless.

Slice order:
1. Venue (Binance mainnet, Binance testnet, Binance demo, HL mainnet, HL testnet)
2. Strategy within venue (cpvc_library.json strategies, KZ directional, gap drift/fade)
3. Regime (Asia, London, US morning, US lunch, US evening, weekend)

A 0.6 aggregate Sharpe can hide +1.2 in one session and -0.6 in another. The session-level slice is the operationally relevant unit.

## Fee drag separation

Always show fees as their own line, not netted into PnL. Fee drag *is* the loss in many small-trade systems:

- HL: ~0.04% per fill (maker) / 0.05% (taker). On 10 fills/day at 0.001 BTC, daily fee = 0.05% × 10 = 0.5% on notional.
- Binance Futures: 0.02% maker / 0.05% taker.

Daily fee drag × 250 trading days = annual return overhead. If the strategy isn't producing 0.5%+/day, the fees are eating the edge.

## Output format

When you give the user an audit, structure it like this:

```
## What I can see
[2-3 lines: what the system looks like at a glance]

## What concerns me, ranked
[Each concern: number, title, evidence, why it matters — with numbers inline]

## What I need to actually judge it
[Concrete file paths / numbers required if evidence is incomplete]

## Bottom line
[1-2 sentence gut call, conditional on the evidence — NO architecture impressionism]
```

**Do not give a verdict without the numbers.** "The infrastructure is overbuilt relative to validated edge" is allowed. "This is a real edge" is not, without the convergence data.

## Related

- `quant-system-audit/SKILL.md` — the 6-question framework (what to assess)
- `references/jul7-audit-worked-example.md` — full worked example
- `trading-strategies/references/catchup-loop-diagnosis.md` — the 0-trade catchup diagnosis recipe (Step 5 of this sequence)
- `binance-api` skill — HMAC signing pitfalls, Algo Order API for SL/TP
- `hyperliquid-development` skill — for the executor architecture context
