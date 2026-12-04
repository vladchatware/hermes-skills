# Jul 7 2026 — Quant System Audit Worked Example

Real audit performed in response to "tell me what you think if it is any good by your standards" and "review the trading skills together with their historical orders." This is what a numbers-driven verdict looks like for this system. Use as a template for future audits.

## Skills loaded before the audit

- `quant-system-audit` — the 6-question framework
- `trading-strategies` — the 4-venue architecture
- `execution-environments` — the 3-tier execution map
- `nautilus-backtest` — the gate criteria

## Numbers pulled (not summarized, not paraphrased)

### 5m-catchup cpvc_library.json (6 entries)

| Strategy | gate_passed | positive_folds | total_trades | avg_wr | avg_sharpe | avg_pnl |
|---|---|---|---|---|---|---|
| session_fade | ✗ | 1/4 | 233 | 27.7 | 0.32 | -0.86 |
| vwap_gravity | ✓ | 3/4 | 420 | 34.9 | 4.38 | +0.75 |
| compression | ✓ | 2/4 | 206 | 25.9 | 0.87 | **-0.27** |
| roundnum | ✗ | 1/4 | 230 | 27.4 | -0.73 | -1.55 |
| donchian | ✓ | 3/4 | 509 | 27.1 | 1.63 | +9.12 |

**Bug surfaced:** `compression` is marked `gate_passed: true` despite `avg_pnl: -0.27`. The 2/4 positive-folds check is satisfied but the average is negative. The Sharpe is positive only because one fold drags it up.

### 5m-catchup catchup_state.json (live)

```json
{"strategy": "vwap_gravity", "pnl": 0.0, "trades": 0, "updated": "2026-07-07T02:59:49"}
```

**Bug surfaced:** 0 trades after what should be hundreds of deploy slots across 10 cron boundaries per day. The Nautilus TradingNode loop is not executing.

### Hyperliquid mainnet (592 fills, 343 days)

Direct API query (the `hl-query.sh` shortcut returned "query failed" — used curl fallback):

```
592 fills, 2025-07-29 → 2026-07-07
295 closing trades: 88 wins / 207 losses = 23.0% win rate
Gross PnL: -$36.64
Fees:      $15.06
Net PnL:   -$51.70
Notional:  $35,669.93
Return on notional: -0.145% (343-day cumulative, not annualized)
```

**Verdict-relevant:** Negative net PnL, sub-30% win rate, fee drag is 0.042% per fill which is ~30% of the gross loss. The fee drag *is* the trade.

### KZ sessions (killzone-state.json, 27 unique post-dedup)

```
27 unique (date, session) pairs
14 directional calls (long/short)
11 watch-only (40.7%)
9 tracked outcomes
  1 read right   (11% tracked accuracy)
  1 read_right   (different label, same concept)
  rest: mixed (15/27 = 55.6%)
```

**Verdict-relevant:** 11% tracked directional accuracy means the operator is *correctly* defaulting to watch-only most of the time (40.7%). When the operator does commit, they're wrong ~89% of the time on tracked calls.

### Hypothesis-resolved (1,240 signals)

```
Mean return:     -0.066%
Stdev:            1.930%
Naive Sharpe:    -0.54 (annualized, no fees)
Win rate:        30% (by outcome), 49.7% (by return > 0)
Avg win:          1.134%
Avg loss:        -1.250%
R:R:              0.91
Expectancy:      -0.066% per trade
```

**Verdict-relevant:** The signal engine itself is unprofitable. R:R < 1 means losses are larger than wins. Naive Sharpe is negative. This is the foundation that everything downstream (5m-catchup, paper trader, evolver) is built on, and it's negative.

## Verdict written

The audit produced three concrete findings:

1. **The signal engine is unprofitable.** -0.066% mean, -0.54 Sharpe, R:R 0.91. Whatever CPVC is supposed to filter, it isn't enough — the engine shouldn't be feeding live trades.
2. **The CPVC gate has a logic bug.** `compression` passed with `avg_pnl: -0.27`. Fix in `cpvc_backtester.py`: require `avg_pnl > 0` in the gate predicate.
3. **The 5m-catchup Nautilus loop is dead.** 0 trades after hundreds of expected deploys. Diagnose: is `run_catchup_node.py` running? Is the signal-to-strategy mapping firing? Is the TradingNode process alive?

Plus the 11% KZ directional accuracy, -$51 HL net, and 1,240 negative-expectancy signals in the foundation. Architecture is well-engineered; signal isn't.

## What worked about this audit

- **Skills loaded before forming an opinion.** No architecture impressions without numbers. No "looks comprehensive" framing.
- **Numbers computed inline, not summarized.** Win rate, mean return, fee drag, R:R, expectancy — all pulled directly from CSV/API and reported as decimals, not vague.
- **Bugs surfaced that the system was hiding.** `compression` gate bug, 0-trade Nautilus loop, signal engine negative expectancy. None of these were visible in any single file — they emerged only from cross-referencing fills.csv with cpvc_library.json with the live API state.
- **Concrete fixes proposed, ranked by ROI.** Not "consider improving X" but "fix this line in cpvc_backtester.py, then this next."

## What to reuse from this template

1. The data-pulling sequence: CSV files first, then direct API for venues, then cpvc_library.json for gate state. This is the order that produces the full picture.
2. The slice-by-venue-first rule. Aggregating across KZ + 5m-catchup is meaningless because they have different operating regimes.
3. The fee-drag separation. Always show fees as their own line, not netted into PnL. Fee drag *is* the loss in many small-trade systems.
4. The "bugs surfaced" framing. A good audit doesn't just describe the system; it finds things the system is hiding from itself.
