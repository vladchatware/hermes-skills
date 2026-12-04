# Targeted Sweep Results — Jun 22, 2026

## What was tested

2,844 systematic combos across 26 defined pattern grids (vol_breakout, rsi_extreme, stop_hunt, vol_exhaust, level_bounce, momentum_divergence, vwap_reclaim, cross_tf_catchup) + uncovered patterns × 18 SL/TP combos (SL 0.15-1.0% × TP ratios 1.0-3.0x).

Full 647,968-candle dataset (2017-08 → 2026-06-22).

## Pipeline

- **Stage 1** (quick pass, 100k candles, 1-fold, multiprocessing × 4)
  Filter: Sharpe > -1.0 & WR > 20%
  Output: survivors passed to Stage 2

- **Stage 2** (full 4-fold chronological CPVC with realism stack)
  Realism: fees deducted (0.0431% taker per fill, 0.014% maker on TP), 0.01-0.02% slippage, max-hold=24 candles (2h), 12-candle embargo between folds
  Gating: all-folds-positive Sharpe, fold spread ≤ 10%, ≥ 30 calls, avg Sharpe ≥ 1.0

## Results

**Zero strategies passed.** 342 Stage 2 results produced, all failing the 10% spread cap.

### Best candidates (by Sharpe/spread ratio)

| Strategy | Sharpe | WR | Spread | Calls |
|----------|--------|----|--------|-------|
| `cx_wr020_overlap` | 20.34 | 84.0% | 19.9% | 876 |
| `cx_L_rm2_00` | 12.40 | 73.0% | 14.5% | 1,111 |
| `cx_lb80` | 12.84 | 73.6% | 15.2% | 2,526 |
| `climax_long` | 11.10 | 70.5% | 19.3% | 10,977 |
| `climax_volume` | 17.30 | 80.8% | 32.3% | 1,461 |

All have Sharpe > 10 and WR > 70%, but fold spread far exceeds the 10% cap. The best relative Sharpe/spread ratio is `cx_wr020_overlap` at ~1.02 Sharpe/spread.

### What the high fold spread means

Every pattern in the grid is regime-dependent — performs well in some sections of the 9-year dataset and poorly in others. CPVC correctly identifies that the "edge" is not stationary across market regimes.

**No single strategy in our grid generalizes across all BTC market conditions with spread < 10%.**

### KZ (killzone) patterns

97 kz_ patterns were tested through CPVC. 49 passed the old-model pass gate (no spread check). Zero passed the realistic CPVC gate with spread ≤ 10%.

- Best kz spread: `kz_sweep_reclaim_wide` at 12.8% (failed — negative Sharpe -10.82)
- Lowest kz spread among passes: `kz_rev2_overlap` at 44.6% spread, Sharpe 3.14

### Key insight

The 3,150 "passes" in cpvc_results.db are **all from the old fantasy model** (no CPVC, no realistic fees/slippage/spread check). These are irrelevant for deployment. The realistic CPVC pipeline successfully filters all of them.

## What this means for strategy development

1. **No grid-sweepable edge exists in our current pattern library.** 2,844 combos × 9 years of data = nil. This is a definitive negative.

2. **If a strategy exists, it's one of:** (a) a regime-specific strategy that only works in certain sessions/market conditions, (b) a strategy whose edge isn't expressible as a deterministic candle function, or (c) a live-execution edge (microstructure, order flow) that can't be backtested.

3. **This is not a pipeline failure.** The CPVC pipeline works correctly — it identified curve-fitting that the old model missed. The negative result is the correct scientific answer.

4. **Future work:** Don't re-run exhaustive grid sweeps on the same pattern library. Consider regime-stratified CPVC (session-specific) or live forward testing for patterns that can't be backtested.
