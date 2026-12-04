# Realism Stack Validation — climax_RDN_sl30 (Jun 22, 2026)

## Purpose

Validate that the improved CPVC (fee+slippage, realistic fill model, session-stratified,
walk-forward, Monte Carlo, max-hold timeout) produces results that match live trading
reality — not the fantasy numbers from the old zero-cost OHLC-cheating CPVC.

## Candidate: climax_RDN_sl30

A strategy that the OLD CPVC (no fees, no slippage, OHLC cheating, MIN_HIT=4, session-blind)
validated with Sharpe 7.45 / 70.2% WR across 3,558 calls in the RDN (bearish) regime.

**Deployed to mainnet on Jun 22.** Live results: consistent losses, every trade stopped
out, PnL negative across all sessions.

## Methodology

`backtest-patterns.py` with all realism improvements enabled:

- **Fee model**: 0.0431% taker entry + 0.01% slippage, 0.0431% taker SL exit + 0.02% slippage,
  0.014% maker TP exit + 0.005% slippage. Confirmed from 460 live HL fills.
- **Entry price variance**: GTC limit at mid, price sampled uniformly within
  `[mid - 0.25×range, mid + 0.25×range]` of entry candle.
- **OHLC conflict resolution**: both SL/TP touched within same candle → close position
  resolves the conflict (loss), not awarding TP.
- **TP fill probability**: Candle body covers TP = 90% fill; wick only = 50%.
- **Session stratification**: Each trade tagged by BKK session (asia_1, asia_2, london, ny,
  asia_overnight). CPVC validation per session.
- **Chronological walk-forward**: 12-candle embargo (1h) between fold boundaries.
  4 folds, all-folds-positive gate, 10% fold spread cap.
- **Monte Carlo entry variance**: 50 runs with randomized entry offset within candle,
  reports p10/p50/p90 distribution.
- **Max-hold timeout**: 24 candles (2h), matches executor's max_hold_seconds=7200.

## Results

### Full CPVC — 18 SL/TP combos, 4 folds, all sessions

| Metric | Value |
|--------|-------|
| Combos tested | 18 (SL 0.15-1.0% × TP ratios 1.0-3.0x, TP > SL only) |
| **Validated** | **0** |
| Best (least bad) | SL=1.0% TP=1.5% |
| Best Sharpe | **-88.85** |
| Current deploy SL/TP (0.30/0.45) | **Negative across all folds** |

### Per session (SL=1.0%/TP=1.5%, the least-bad config)

| Session | Sharpe | WR | Calls |
|---------|--------|----|-------|
| asia_1 | -72.04 | 21% | 277 |
| asia_2 | -53.66 | 26% | 389 |
| london | -65.50 | 25% | 453 |
| ny | -56.11 | 28% | 480 |
| asia_overnight | -68.48 | 22% | 936 |

### Monte Carlo (50 runs, SL=0.30%/TP=0.45%)

| Metric | Value |
|--------|-------|
| p10 (worst 10%) | -1,180% |
| p50 (median) | -1,160% |
| p90 (best 10%) | -1,139% |
| Zero positive runs | 50/50 negative |

### Comparison: Old CPVC vs Realistic

| Metric | Old CPVC (fantasy) | New CPVC (realistic) |
|--------|-------------------|---------------------|
| Entry | Candle close | GTC mid ± quarter range |
| Fees | $0 | $0.028 entry + $0.028 SL / $0.009 TP |
| SL/TP conflict | TP wins | Close resolves = loss |
| TP fill | 100% | 90% body / 50% wick |
| Session filter | None | Per-session validation |
| Embargo | None | 12 candles |
| Validation gate | avg Sharpe ≥ 1.0, 30 calls | All folds positive, ≤ 10% spread |
| **Result** | **Sharpe 7.45** | **Sharpe -88.85** |

## Interpretation

The old CPVC was a fantasy engine. It systematically over-estimated performance
by 800%+ (from wildly positive to deeply negative). The new CPVC correctly
identifies that climax_RDN_sl30 has no edge at any SL/TP combination — which
matches what live trading showed (consistent losses, 0 validated combos across
18 SL/TP pairs).

**Key lesson**: A strategy that passes the old zero-cost CPVC with Sharpe > 5
should NOT be trusted. Re-validate with the realism stack before deploying.
The realism stack is authoritative; the old CPVC is only useful for screening
out truly hopeless patterns (pre-commit filter).

## Root cause: why climax_RDN has no edge under realistic conditions

1. **Fee drag kills tight SL**: At 0.30%/0.45%, round-trip fees consume ~20% of
   TP profit and make SL losses ~29% worse. The breakeven WR shifts to ~56%.
2. **Entry fill variance**: GTC at mid means actual entry can be 0.1-0.2% worse
   than the candle close price the backtest assumed. Tight SL targets get erased.
3. **TP fill probability**: Wick-only touches (50% fill rate) mean half of potential
   winners don't actually fill at TP. Those trades ride until SL or timeout.
4. **OHLC conflict resolution**: When both SL and TP trigger within the same candle
   (common in volatile bearish regimes), the trade is a loss — not a win.
5. **Session dependence**: No session performs above 28% WR. The edge doesn't exist
   in any market condition.
