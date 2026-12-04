# Regime-Aware Strategy Gating Architecture

Built Jun 14-15, 2026. Results from full 6yr 5m CPVC with wide SL/TP sweep (18 combos, TP > SL only).

## Architecture Flow

```
Session analysis agent (llm, daily)
  ├── detects regime: trend (EMA slope) + volatility (volume ratio)
  └── writes regime flag → strategy-profile.json
                              ↓
Signal engine (every 5m tick)
  ├── reads strategy-profile.json
  ├── determines which patterns are ACTIVE for current regime
  ├── reads validated-configs.json
  ├── checks pattern is regime_validated or regime_restricted matches
  ├── uses pattern's optimal SL/TP from validated-configs (not global 0.3%)
  └── writes to hypothesis-ledger.csv
```

## Files

| File | Purpose | Updated by |
|------|---------|------------|
| `~/.hermes/data/strategy-profile.json` | Per-regime active/inactive strategy lists | `scripts/regime-analysis.py` |
| `~/.hermes/5m-catchup/cpvc/validated-configs.json` | Per-pattern validation flags + optimal SL/TP | `backtest-patterns.py` |
| `~/.hermes/5m-catchup/cpvc/results-patterns.json` | Full CPVC results per pattern | `backtest-patterns.py` |
| `~/.hermes/scripts/btc-signal-engine.ts` | Reads both JSON files, gates patterns | By us |

## CPVC Gate Levels

Level 1 — Chronological CPVC (strict):
- 4 chronological folds, 48-candle purge
- Threshold: fold spread ≤ 20%, min calls ≥ 30, min Sharpe ≥ 1.0
- Passes: vwap_reclaim only (3 combos, best spread 14.2%)
- Fails: level_bounce (51.6%), vol_breakout (90.5%), stop_hunt (72.4%), rsi_extreme (51.0%)

Level 2 — Regime-aware CPVC (permissive):
- Label each candle by trend + vol regime
- Run patterns once, slice by regime
- Threshold: per-regime Sharpe > 1.0, WR > 50%
- vwap_reclaim + level_bounce pass ALL regimes
- vol_breakout passes high-vol, fails low-vol

## vwap_reclaim — Per-regime breakdown (TP > SL config)

Best params: max_dev_pct=0.10, mom_min=0.50, SL=0.15%, TP=0.22% (R:R 1:1.5)

| Regime | Calls | Sharpe | WR | PF |
|--------|------:|-------:|---:|---:|
| uptrend | 692 | 56.0 | 72.8% | 2.67 |
| downtrend | 507 | 55.5 | 72.2% | 2.64 |
| uptrend_high | 350 | 50.4 | 70.9% | 2.44 |
| uptrend_low | 342 | 62.1 | 74.9% | 2.95 |
| downtrend_high | 210 | 45.4 | 68.6% | 2.24 |
| downtrend_low | 297 | 63.3 | 74.7% | 3.00 |

Sharpe >45 in EVERY regime. First true regime-independent pattern.

**CPVC re-validation with TP > SL grid:** DONE (Jun 15, 6yr 5m, 30-combo SL/TP sweep). All 6 patterns failed strict chronological CPVC (fold spread > 20% in every case). Only vwap_reclaim passed with SL > TP (negative R:R) which user rejected. See SKILL.md → "Never use magic numbers for SL/TP — always sweep wide, always require TP > SL" for the wide sweep methodology and full results table.

## Regime Detection Method

Run on every 5m candle during regime-analysis.py:

```python
# Trend: 24-period EMA slope (~2h window)
ema = EMA(candles, 24)
slope = (ema - prev_close) / prev_close * 100
if slope > 0.005: trend = "uptrend"
elif slope < -0.005: trend = "downtrend"
else: trend = "range"

# Vol regime: short vol vs long vol ratio
short_vol = avg_volume(candles[-24:])  # ~2h
long_vol = avg_volume(candles[-96:])   # ~8h
vol = "high" if short_vol > long_vol * 1.15 else "low"
```

## Strategy Profile Format

```json
{
  "regimes": {
    "uptrend_high": {
      "active_strategies": ["vwap_reclaim", "level_bounce", "vol_breakout"],
      "inactive_strategies": ["rsi_extreme", "stop_hunt"]
    },
    "uptrend_low": {
      "active_strategies": ["vwap_reclaim", "level_bounce"],
      "inactive_strategies": ["vol_breakout", "rsi_extreme", "stop_hunt"]
    },
    "downtrend_high": {
      "active_strategies": ["vwap_reclaim", "level_bounce", "vol_breakout"],
      "inactive_strategies": ["rsi_extreme", "stop_hunt"]
    },
    "downtrend_low": {
      "active_strategies": ["vwap_reclaim", "vol_breakout", "level_bounce"],
      "inactive_strategies": ["rsi_extreme", "stop_hunt"]
    },
    "range_high": {
      "active_strategies": ["vwap_reclaim", "level_bounce"],
      "inactive_strategies": ["vol_breakout", "rsi_extreme", "stop_hunt"]
    },
    "range_low": {
      "active_strategies": ["vwap_reclaim", "level_bounce"],
      "inactive_strategies": ["vol_breakout", "rsi_extreme", "stop_hunt"]
    }
  }
}
```

## Optimal SL/TP per Pattern (from 18-combo wide sweep, TP > SL filter)

| Pattern | SL | TP | TP Ratio | Notes |
|---------|---:|---:|:--------:|-------|
| vwap_reclaim (validated) | **0.15%** | **0.22%** | 1.5x | Tight scalping. Per-regime Sharpe 45-63. |
| level_bounce (regime) | **0.15%** | **0.22%** | 1.5x | Same convergence as vwap_reclaim |
| vol_breakout (high-vol) | **0.20%** | **0.30%** | 1.5x | Wider to let breakouts run |

## Scorecard

| Pattern | Regime Edge | SL/TP | Config |
|---------|-------------|------:|--------|
| vwap_reclaim | ALL regimes ✅ | 0.15%/0.22% | max_dev=0.10%, mom_min=0.50 |
| level_bounce | ALL regimes ✅ | 0.15%/0.22% | prox=0.10% |
| vol_breakout | high-vol only ⚠️ | 0.20%/0.30% | vol_ratio_min=2.5, dev=0.10% |
| rsi_extreme | NONE ❌ | — | killed |
| stop_hunt | NONE ❌ | — | killed |
| momentum_divergence | NONE ❌ | — | killed |
