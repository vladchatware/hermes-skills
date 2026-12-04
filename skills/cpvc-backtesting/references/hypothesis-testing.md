# Feature Hypothesis Testing Framework

Each CPVC call now carries a structured `features` dict that enables per-dimension win-rate analysis. The evolver consumes this to decide which trigger conditions add edge and which are noise.

## Feature schema

Every call recorded by `backtest.py` includes:

```python
{
  "features": {
    "trigger_sources": ["macro_resistance", "bearish_fvg"],  # multi-hot
    "vwap_distance_pct": -0.45,     # (price - VWAP) / VWAP * 100
    "gap_session": True,
    "liq_drop": False,
    "h4_bearish": True,
    "w_bearish": True,
    "h4_range": False,
    "m15_trend": "downtrend",
    "conv_boost": 3
  }
}
```

New features: add a key to the `features` dict in `evaluate_triggers()`. That's it — `slice_by()` and the metrics output pick it up automatically.

## How the evolver uses this

In the `### 1.5 CPVC cross-validation analysis` section of `btc-evolver` SKILL.md, the agent compares per-source WR to overall WR:

| Pattern | If true | If false |
|---------|---------|----------|
| `macro_resistance` WR > overall | Structural levels at 4H add edge. Reinforce. | Macro levels are noise — check proximity threshold. |
| `bearish_fvg` WR > overall | FVG-triggered calls outperform baseline. Weight FVG higher in detector. | FVGs may be stale or the directional confirmation is too loose. |
| `gap_session` True > False | Gap edge is materializing. Keep gap as booster. | The gap edge isn't materializing — consider removing from conv_boost. |
| `neg_extended` > overall | Mean reversion from below VWAP works. Keep as conviction signal. | VWAP extension isn't predictive — consider removing. |
| `pos_extended` < overall | Chasing above VWAP is losing. Confirms the hypothesis. Strong signal. | VWAP extension might not apply in current regime. |

## Cross-fold analysis

For each feature value, check the WR range (min-max) across CPVC folds:

- Narrow range (< 15pp spread) = robust edge, regime-independent
- Wide range (> 25pp spread) = regime-dependent, works only in certain markets
- Negative avg PnL in any fold = "feature regime risk" — edge disappears in some regimes
