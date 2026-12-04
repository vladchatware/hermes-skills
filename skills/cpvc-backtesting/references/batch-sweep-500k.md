# 500K Batch Sweep — 2-Stage CPVC Backtest

Run Jun 22, 2026. PID 68911.

## Motivation

Standard CPVC tests ~4,600 combos per full run. With 26 patterns × ~10 param combos × 18 SL/TP, the search space is ~4,680 — too small to find edge in BTC's noisy 5m data. Expanded grids (10+ values per dimension) + random fill pushes to 500K combos.

## Expanded param grids

The `EXPANDED_GRIDS` dict in `batch-sweep.py` overrides `PATTERN_GRIDS` from `backtest-patterns.py` with 10+ values per dimension:

| Pattern | Dimensions | Combos per pattern |
|---------|-----------|-------------------|
| vol_breakout | volume_ratio × price_dev (10×10) | 100 × 18 SL/TP = 1,800 |
| rsi_extreme | oversold × overbought (6×6) | 36 × 18 = 648 |
| stop_hunt | sweep_pct (10) | 10 × 18 = 180 |
| vol_exhaust | spike_vol × exhaust_candles (9×4) | 36 × 18 = 648 |
| level_bounce | proximity_pct (11) | 11 × 18 = 198 |
| momentum_divergence | rsi_low × rsi_high × mom_threshold (7×7×8) | 392 × 18 = 7,056 |
| vwap_reclaim | max_dev × mom_min (10×8) | 80 × 18 = 1,440 |
| cross_tf_catchup | trend_strength × pullback × confirm (7×7×4) | 196 × 18 = 3,528 |

Expanded total from grid patterns: ~15,500 combos
+ uncovered patterns (original grids): ~1,500 combos
+ random fill to 500K: ~483,000 combos

## Random fill strategy

Random sampling picks pattern → random param values from expanded grid → random SL/TP combo. Seed 42 for reproducibility. The shuffle ensures each worker gets a representative cross-section.

## Results (expected)

Stage 1 rejects ~95% at sharpe > -2.0 & wr > 25% gate. Stage 2 runs full CPVC on ~25K survivors. Validation rate historically < 0.1% (only vwap_reclaim passed full 4-fold with TP>SL).

## Script location

`~/.hermes/5m-catchup/cpvc/batch-sweep.py`

## Dependencies

- `backtest-patterns.py` (loaded via importlib for hyphenated filename)
- `cpvc_results.db` (SQLite, schema: cpvc_results table)
- `klines.db` (647K 5m BTC candles)
- Python 3.11+ with multiprocessing (fork mode)
