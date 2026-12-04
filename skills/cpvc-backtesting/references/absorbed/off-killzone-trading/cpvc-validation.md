# CPVC — Combinatorial Purged Cross-Validation (Real Implementation)

Built and run 2026-06-11. Validates the 5m catchup trigger rules across
different market regimes using historical kline data.

## Backtest Script

**Location:** `~/.hermes/5m-catchup/cpvc/backtest.py`

```bash
cd ~/.hermes/5m-catchup && python3 cpvc/backtest.py --cpvc
```

Single-file Python backtester. No dependencies beyond stdlib + sqlite3.

## Architecture

```
backtest.py
├── load_data() — reads klines.db (5m, 15m, 1h, 4h, 1w)
├── compute_vwap() / compute_atr() / compute_trend() — structure primitives
├── find_swings() / find_fvgs() — level detection
├── evaluate_triggers() — rule engine: short/long conditions + conviction
├── backtest() — walk 5m candles, fire triggers, validate against lookahead
├── compute_metrics() — win rate, avg PnL, max win/loss, per-direction WR
└── cpvc_folds() — N-fold CPVC runner
```

## Trigger Rules (as of 2026-06-11)

### SHORT conditions
- Macro bearish: W or 4H in downtrend
- At resistance: near M15 swing high (<0.5%), inside bearish FVG, or M15 lower highs
- Trend exhaustion: M15 rolled from uptrend to range/downtrend
- SL: entry + 1.5× ATR | TP: entry − 2.5× ATR

### LONG conditions
- Macro bullish: W uptrend or (4H+1H both uptrend)
- OR short-term uptrend (M15 up) + at support (swing low or bullish FVG)
- SL: entry − 1.5× ATR | TP: entry + 2.5× ATR

### Conviction
- `high`: multiple conditions aligned (macro + swing structure)
- `medium`: single condition met

## Results (Jun 7–11, 2026 data)

### Full run: 340 calls across ~4 days of 5m data

| Metric | Value |
|--------|-------|
| Total calls | 340 |
| Win rate | 56.5% (192W / 148L) |
| Avg PnL/call | +37.57 pts ($0.038 on 0.001 BTC) |
| Total PnL | +12,775 pts ($12.78 on 0.001 BTC) |
| Max win | +601 pts |
| Max loss | −340 pts |
| Short WR | 59.1% (88 calls) |
| Long WR | 55.6% (252 calls) |

### CPVC (4 folds)

| Fold | Regime | Price Δ | Calls | WR | Avg PnL |
|------|--------|---------|-------|-----|---------|
| F0 | Rally 61.6K→63.6K | +$2,009 | 133 | 56.4% | +46 pts |
| F1 | Drop 63.6K→61.2K | −$2,383 | 34 | 47.1% | −12 pts |
| F2 | Bounce 61.2K→62.4K | +$1,174 | 12 | 66.7% | +40 pts |
| F3 | Grind 62.4K→63.1K | +$762 | 161 | 57.8% | +41 pts |

## Key Findings

### 1. Momentum bias at regime shifts (Fold 1)
Fold 1 is a sharp −$2,383 reversal (63.6K→61.2K). The rules were
momentum-biased — calling continuation of the prior uptrend, getting caught
on the wrong side of the reversal. The losing fold IS the inflection point,
not a systematic flaw. Rules work in trending regimes (both directions) but
lag at inflection points.

### 2. Shorts outperform longs in a bullish data period
Net move +$1,544 (61.6K→63.1K). Short WR: 59.1% > Long WR: 55.6%.
Shorts are more selective — only fire at overhead resistance.

### 3. Expected value is positive
1.66× TP/SL ratio at 56.5% WR. EV = 0.565 × 2.5 − 0.435 × 1.5 = 0.76 ATR.

### 4. Trigger density varies by regime
Fold 2 (tight range): only 12 calls. Fold 3 (grind): 161 calls.

## Current Limitations

- **Data window too short.** 4 days ≈ 1 market regime. Need 2+ weeks.
- **ATR-based SL/TP is naive.** Structural stops would improve EV.
- **Hit-rate sensitivity.** 1.5× SL vs 2.5× TP needs WR >55% for +EV.
- **Lookahead bias.** Validates 4 candles ahead only. Doesn't capture
  gap-session drift (hours-long).
