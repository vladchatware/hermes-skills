# Backtest Realism Gaps — Why CPVC Overstates Live Edge

CPVC scores (94% WR, Sharpe 42 on paper) don't transfer to live (28% WR).
These are the specific failure modes, ordered by impact severity.

## 1. Entry at close price — zero fill realism

**Backtest:** `price = candles[i]["close"]` — assumes perfect fill at candle close.
**Live:** GTC limit at mid-price. May not fill if price doesn't trade through.

**Impact:** Overstates entry quality. Backtest enters at exactly the close; live may
enter 0.02-0.05% above/below, which for tight SL/TP (+0.0439% spread cross)
consumes 10-20% of the target distance before price moves.

**Fix:** Randomize entry price uniformly within the candle range. Run Monte Carlo
to get a distribution of outcomes.

## 2. OHLC SL/TP detection — the worst cheating in backtesting

**Backtest:** If the candle's high touches TP, the trade wins — even if the close
is at SL, and even if the limit order never filled because the spike was only one
bid level wide.

**Live:** SL is a market trigger — fills at the NEXT price after trigger, with
slippage. TP is a resting limit — only fills if sufficient volume trades at that
level.

**Fix:** Model the order book — limit orders only fill if price trades at the
limit price. Market orders fill at next available price with slippage.

The CPVC now resolves OHLC conflicts by candle structure:
- If close is beyond TP → TP filled
- If close is beyond SL → SL hit
- If candle body covers one level → that level is more likely
- If both in wicks → favour TP (limit orders fill at any price, SL has slippage)

## 3. MIN_HIT = 4 — artificially capped lookahead

**Backtest:** Only looks 4 candles ahead (20 min on 5m). Trades still open at
candle 5 are force-closed at market.

**Live:** Max hold is 7200s (2h). Trades can ride for 6x longer.

**Impact:** Two biases:
- Survivor: only fast-resolving trades count. Slow winners cut early.
- Loss capping: trades that would reverse and hit SL after candle 6 are closed
  before the loss develops.

**Fix:** Added `--max-hold=N` CLI flag. Default MIN_HIT=4 for sweeps (speed),
use `--max-hold=24` (2h, matches executor) for final validation.

## 4. Real fees — confirmed from HL fills

**Backtest:** `pnl = (exit - entry) / entry * 100` — zero deduction.
**Live:** 0.0431%/fill taker fee (confirmed from 460 HL fills, $25,587 notional).

**Per-trade cost (0.001 BTC @ $64K):**
- Entry: **$0.028** (user confirmed: "$0.03 every time we open the trade")
- SL exit (market trigger): $0.028
- TP exit (limit fill, maker rebate): $0.009
- Round trip via SL: $0.056
- Round trip via TP: $0.037

The old estimate of 0.0439% was close — actual is 0.0431%. More importantly, **TP limit fills get a ~65% fee discount** via maker rebate (0.014% instead of 0.0431%), so the blended round-trip cost depends on exit type.

Impact at various SL/TP levels (using confirmed 0.0431% taker, 0.086% worst-case round trip):

| SL%   | TP%   | Fee as % of TP | Fee as % of SL | Breakeven WR |
|-------|-------|---------------|---------------|-------------|
| 0.15% | 0.22% | 39.1%         | 57.3%         | 63.8%       |
| 0.30% | 0.45% | 19.1%         | 28.7%         | 55.2%       |
| 0.50% | 1.00% | 8.6%          | 17.2%         | 53.4%       |

At 0.15%/0.22%, a strategy needs 63.8% WR just to break even. A 60% WR strategy
loses money in reality despite looking profitable in backtest.

**Live evidence (54 5m-catchup trades, Jun 22+):**
- Gross PnL: -$0.85
- Fees paid: **$1.27** (fees exceed the gross loss — trade direction AND fee burden are both negative)
- Net: -$2.12
- Fee rate of gross notional: 60% of losses are eaten by fees alone

## 5. TP fill probability — wick-touches don't always fill

**Backtest:** TP fills 100% of the time when candle high/low touches it.
**Live:** A resting limit TP fills only if enough volume trades at the limit price.
A wick spike through TP that immediately reverses frequently leaves the order unfilled.

**Fix (CPVC, Jun 22):** Two-tier TP fill probability:
- Candle body covers TP level: 90% fill probability
- Only wick touches TP level: 50% fill probability
- On failed TP fill: continue scanning for SL or timeout
- Constants: `TP_FILL_BODY = 0.90`, `TP_FILL_WICK = 0.50`

## 6. Entry price variance — Monte Carlo distribution

**Backtest:** Single entry at close (deterministic).
**Live:** GTC limit at mid fills at whatever price the book traded at that moment.

**Fix (CPVC, Jun 22):** Entry price sampled uniformly from `[mid - 0.25×range, mid + 0.25×range]` of the entry candle. `monte_carlo_backtest()` runs 50 iterations with different seeds and reports p10/p50/p90 of net PnL.

**Impact:** Entry sensitivity (p90-p10 spread) quantifies how much the strategy depends on perfect entry. If entry_sensitivity > strategy's total edge, the strategy is fragile.

## Data collection for realistic simulation

**Binance tick data on Kaggle** is trades-only (no order book). 72GB for Jul-Dec 2022 CSV files. Not worth downloading for fill simulation — same limitation as OHLC but with more rows.

**HL data collector** (built Jun 22, Rust daemon via launchd):

Binary: `~/.hermes/5m-catchup/src/bin/hl_data_collector.rs`
Daemon: `ai.hermes.hl-data-collector` (launchd, auto-start, keep-alive)
Data: `~/.hermes/data/hyperliquid/YYYY-MM-DD/`

| Data | Source | Rate | Est. storage |
|------|--------|------|-------------|
| L2 book (20 levels) | HL WS l2Book | sampled every 5s | ~5-10MB/day |
| Trades (individual) | HL WS trades | all trades | ~20-30MB/day |
| Total | | | ~1GB/month |

L2 sampling at 5s is sufficient to reconstruct the order book for fill simulation at trading frequency. Full resolution (200ms) would be 6x more storage for negligible improvement in backtest accuracy.

## Backlog — bridge the gap

Kanban board `backtest-realism` at `~/.hermes/kanban/boards/backtest-realism/` tracks the remaining work.

All P1-P6 items are done. P7 is deferred — needs 2+ weeks of HL tick data for calibration.

| Priority | Card | Status |
|----------|------|--------|
| P1 | ✅ Fee + slippage to CPVC | **done** — 0.0431%/0.014% fees + slippage modeled |
| P1 | ✅ HL data collector daemon | **done** — Rust daemon, L2 @ 5s + trades |
| P2 | ✅ Realistic fill model | **done** — GTC entry, OHLC conflict resolution, TP fill prob |
| P3 | ✅ Session-stratified CPVC | **done** — per-session evaluation for 5 BKK sessions |
| P4 | ✅ Chronological walk-forward | **done** — 12-candle embargo, all-folds-positive gate, 10% spread |
| P5 | ✅ Monte Carlo entry variance | **done** — 50-run distribution, p10/p50/p90 |
| P6 | ✅ Max-hold timeout | **done** — --max-hold=N flag, up to 24 candles |
| P7 | ⏳ Calibrate vs forward test | **deferred** — needs 2+ weeks HL tick data |

## 7. Spread cross — HL is tighter than estimated

**Backtest:** Enters at close — no spread.
**Live:** GTC limit at mid price. L2 book snapshot confirms HL BTC spread is
~0.16 bps (0.0016%) — far tighter than the 0.02% estimate. Spread itself is
negligible for 0.30%+ strategies. However, the limit order may not fill if price
doesn't trade through the mid — this is a **fill probability** issue, not a
spread cost issue.

**Actual HL L2 snapshot (Jun 22, bid $64,498 / ask $64,499):**
- Spread: 0.16 bps
- Bid depth (top 20 levels): 286 BTC
- Ask depth (top 20 levels): 19 BTC (thin ask side)
- Mid price entry at $64,498.50

## 8. Session-blind evaluation

**Backtest:** Runs across ALL hours. A strategy that fires 80% during Asia
overnight (72% WR) and 20% during London (32% WR) reports a blended 64% WR.
Manager deploys to London → bleeds.

**Fix:** CPVC now tags every candle with BKK session and can filter evaluation
to a single session via `session_filter` parameter or `--by-session` mode.
Strategies must validate in the session they'll be deployed to.

BKK session mapping:
- asia_1: 7-9
- asia_2: 10-13
- london: 14-17
- ny: 18-21
- asia_overnight: 22-6

## 9. Fold consistency vs regime diversity

**Current CPVC:** 4 contiguous chronological folds. Gate is fold spread ≤ 10%.
+ 12-candle embargo between folds.
**Problem (old):** 20% fold spread let inconsistent strategies pass.
**Stricter gate (Jun 22):** All folds must have positive Sharpe individually,
not just on average. Fold spread capped at 10%.

## Diagnosis Checklist

When investigating backtest→live PnL gap:

```
[ ] Fee drag > 20% of TP?   → fees eat the edge (upgrade to wider SL/TP)
[ ] MIN_HIT < max_hold?     → lookahead too short (use --max-hold=24)
[ ] Entry at close only?    → fill realism missing (Monte Carlo needed)
[ ] OHLC SL/TP detection?   → overstates win rate (conflict resolution added)
[ ] TP fill probability?    → wick-touches don't always fill (TP_FILL_BODY/WICK)
[ ] Session-blind eval?     → wrong deployment session (use session-stratified)
[ ] Fold spread > 10%?      → chronological split mismatch (check all_positive)
```

## Calibration procedure

1. Replay each live trade's entry conditions through the backtest model
2. Compare: model says ±X%, live was ±Y%
3. Compute systematic bias: `bias = avg(backtest_pnl - live_pnl)`
4. Adjust slippage/fee/fill-prob until bias < 0.1%
5. Re-run CPVC with calibrated model — the real sharpe is the calibrated one

Calibration requires 2+ weeks of HL tick data (L2 + trades). Collector started
Jun 22 — revisit when data accumulates.
