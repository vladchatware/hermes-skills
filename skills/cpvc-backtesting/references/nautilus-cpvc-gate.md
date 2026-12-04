# Nautilus CPVC Gate — Realistic Backtesting

The `cpvc_backtester.py` at `~/.hermes/5m-catchup/nautilus/cpvc_backtester.py` is the Nautilus-based CPVC engine. Unlike the vectorized backtests (backtest-patterns.py, backtest.py), this runs through the full Nautilus BacktestEngine — same engine as live TradingNodes. This makes it the definitive gate.

## Why Nautilus for the gate (not screening)

| Phase | Engine | Speed | Purpose |
|-------|--------|-------|---------|
| Phase 1: Screen | Vectorized (backtest-patterns.py, bulk_runner.py) | ~1000 configs/s | Narrow 77K → ~20 |
| Phase 2: Gate | Nautilus (cpvc_backtester.py) | ~0.17 configs/s | Validate survivors |
| Phase 3: Live | Nautilus TradingNode | Real-time | Deploy survivors |

**Never use Nautilus for screening.** At 6s/backtest, 77K configs would take 128 hours. Vectorized screening takes minutes.

## Realistic costs (applied by cpvc_backtester.py)

```python
maker_fee = Decimal("0.0005")  # 0.05% — bundles 0.01% actual + 0.04% spread
taker_fee = Decimal("0.0010")  # 0.10% — bundles 0.03% actual + 0.07% slippage+spread
FillModel(prob_fill_on_limit=0.7, prob_slippage=0.3)
```

**Without these, results are fantasy.** A compression config went from Sharpe 4.55 (BestPriceFill + 0.01/0.03% fees) to Sharpe 0.32 (FillModel + 0.05/0.10% fees) — same 35 trades, same bars, 5K bars.

## Gate criteria

- 4-fold CPVC on 500K bars
- Sharpe ≥ 0.5 across folds
- Trades ≥ 30
- ≥ 2 of 4 folds positive PnL

## Key files

| File | Purpose |
|---|---|
| `~/.hermes/5m-catchup/nautilus/cpvc_backtester.py` | Nautilus 4-fold CPVC engine |
| `~/.hermes/5m-catchup/nautilus/run_cpvc_gate.py` | Batch runner for phase-1 survivors |
| `~/.hermes/5m-catchup/nautilus/cpvc_library.json` | Survivor configs from phase-1 screen |
| `~/.hermes/5m-catchup/nautilus/sweep_mass.py` | Nautilus-based phase-1 screen (SLOW — only use for small config spaces) |

## cpvc-worker profile

There is a dedicated Hermes profile at `~/.hermes/profiles/cpvc-worker/` for CPVC work:
- Has `cpvc-runner.md` skill for task execution
- Uses kanban task queue system
- Has its own cron jobs, state DB, and skills
- 7,328 historical results in `cpvc_results.db`

**Always use cpvc-worker profile for CPVC runs.** Never run from default profile.

## Pitfalls

1. **Building new before checking existing**: Before writing a new backtester, check `~/.hermes/5m-catchup/cpvc/` and `~/.hermes/5m-catchup/nautilus/cpvc_backtester.py`. The cpvc-backtesting skill already documents the full pipeline.

2. **Hand-holding job runs**: Don't run sweeps/CPVC manually and babysit them. Use the cpvc-worker profile with cron jobs or delegate_task.

3. **Nautilus for phase-1 screening**: 6s/backtest kills throughput. Use vectorized sweep engines for screening.

4. **No realistic costs without FillModel**: Default BacktestEngine uses BestPriceFillModel — zero slippage, perfect fills. Always configure FillModel + inflated fees.

5. **Small sample noise**: Configs with <30 trades on 5K bars are statistical artifacts. Phase 2 CPVC on 500K bars is the real gate.

## Benchmarks (Jul 7, 2026)

Compression strategy (atr_fast=5, atr_slow=20, compress_ratio=0.6, SL=0.3%, TP=1.5%), 5000 bars, 0.001 BTC:

| Config | S | Trades | PnL | Notes |
|--------|---|--------|-----|-------|
| BestPriceFill, 0.01/0.03% fees | 4.55 | 35 | +$0.15 | Fantasy |
| FillModel(0.7,0.3), 0.05/0.10% fees | 0.32 | 35 | -$0.03 | Realistic |

Fee inflation impact: old fees $5.11 PnL → new fees $0.90 PnL on the same donchian config (8 wins, 58 losses). Per-trade cost difference: $0.064.
