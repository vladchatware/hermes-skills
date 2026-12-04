# CPVC → Nautilus Backtest Gap

## Systematic discrepancy

CPVC and Nautilus backtests measure **different things** about a strategy. They can disagree by orders of magnitude.

| Dimension | CPVC | Nautilus BacktestEngine |
|-----------|------|------------------------|
| Entry price | Candle close (idealized) | Next bar's open (bar_execution) |
| Fill model | Guaranteed at target price | Order matching engine + exchange rules |
| Slippage | Zero | Bid/ask spread + price impact |
| Commissions | Configurable (default 0%) | Per-fill deduction |
| Reduce_only | Not simulated | Enforced — cancels conflicting orders |
| Position management | Single position per direction | Full position lifecycle |
| Multi-asset | No | Yes (but not used for BTC) |
| Bar type | Raw OHLC array | `Bar` objects with `BarType` |

## Scale of disagreement (cx_climax patterns, 150K 5m candles)

| Pattern | CPVC Sharpe | Nautilus Sharpe | Gap |
|---------|-------------|----------------|-----|
| cx_wr020_overlap (market entry) | ~17 | -0.40 | **40×** |
| cx_rm3_00 (market entry) | ~17 | -0.004 | **4000×** |
| cx_rm3_00 (limit entry) | ~17 | +0.55 | **30×** |

## Root cause

The climax reversal pattern identifies exhaustion candles — the signal candle closes at an extreme. When CPVC enters at **that candle's close**, it gets the best possible price. When Nautilus enters at **the next bar's open**, price has already moved 0.03-0.1% past the extreme — which represents 15-30% of the TP target distance.

**Limit entry closes the gap.** By placing a GTC limit at the signal candle's high/low instead of market at close, Nautilus fills at the same extreme CPVC assumed was available. In the cx_rm3_00 A/B test, the same 31 signals went from Sharpe -0.004 (market) to +0.55 (limit).

## Actionable rules

1. **Never trust CPVC Sharpe > 5** for tight SL/TP (<0.5%) strategies without Nautilus validation. They're inflated by the idealized entry.
2. **Always test entry method as a variable.** For any reversal strategy, run A/B test: market at close vs limit at extreme. If Sharpe flips sign, entry method is the dominant variable.
3. **CPVC is for discovery; Nautilus is for validation.** Use CPVC to screen 100+ combinations and find promising SL/TP/params. Use Nautilus to confirm the top 3-5 candidates survive realistic execution.
4. **If a pattern only works in CPVC at Sharpe < 3, don't bother with Nautilus.** The unrealistic entry inflates marginal patterns by 2-10×. Only patterns that show real dominance in CPVC have any chance of surviving Nautilus realism.

## Multi-pattern sweep methodology

Running multiple Nautilus `BacktestEngine` instances in the same Python process crashes with:
```
panicked at crates/common/src/ffi/logging.rs:198:14:
Failed to initialize logging: attempted to set a logger after
the logging system was already initialized
```

**Fix:** Run each pattern × entry method combination as a separate **subprocess**. Each process creates exactly one `BacktestEngine`, runs the backtest, prints a JSON result line, and exits.

### Sweep architecture

```
run_sweep.py (orchestrator)
  ├──→ subprocess: sweep_single.py (pattern=A, entry=limit@extreme, SL=0.20%/TP=0.27%) → JSON
  ├──→ subprocess: sweep_single.py (pattern=A, entry=limit@close,  SL=0.20%/TP=0.27%) → JSON
  ├──→ subprocess: sweep_single.py (pattern=B, entry=market,       SL=0.20%/TP=0.27%) → JSON
  └── aggregate results, print table
```

Each `sweep_single.py`:
1. Loads 200K 5m bars from `klines.db` (shared across subprocesses — SQLite handles concurrent reads)
2. Creates one `BacktestEngine` with a single venue/instrument/strategy
3. Runs the backtest
4. Prints `json.dumps({"desc","trades","sharpe","pf","wr","pnl","avg_win","avg_loss","max_loss"})`
5. Disposes the engine and exits

### Entry method A/B variables

Test these entry methods for every candidate pattern:

| Entry method | limit_price | Fills when | Best for |
|-------------|-------------|-----------|----------|
| Market at signal close | N/A (market order) | Next bar open | Patterns detected at bar close (default CPVC) |
| Limit at signal candle extreme | "extreme" | Price retraces to the signal candle's high/low | Climax/doji patterns with wick rejection |
| Limit at signal candle close | "close" | Price revisits the signal candle's close | Counter-trend patterns where the close IS the signal |

**Key finding:** `limit_price = "close"` is equivalent to market in bar_execution mode (the next bar fills at that level), but in live trading a GTC limit at close can fill at a better price if the mid retraces. The `sweep_single.py` approach makes it trivial to test all three.

### Concrete example — ct_early_rev_trap sweep

The counter-intuitive early reversal trap (111K CPVC calls, Sharpe 4.26) was tested across 5 entry/SL/TP variants:

| Variant | Trades | Sharpe | PF | WR | PnL |
|---------|--------|--------|----|----|-----|
| limit@extreme SL0.20%TP0.27% | 28 | -1.66 | 0.58 | 36% | -$1.22 |
| **limit@close SL0.20%TP0.27%** | **308** | **3.96** | **2.74** | **45%** | **+$10.09** |
| limit@extreme SL0.15%TP0.22% | 154 | -0.45 | 0.10 | 42% | -$13.89 |
| limit@close SL0.15%TP0.22% | 256 | 3.62 | 2.74 | 42% | +$6.45 |
| market SL0.20%TP0.27% | 308 | 3.96 | 2.74 | 45% | +$10.09 |

This was the **first pattern in the CPVC catalog to survive the Nautilus validation step** with a genuine edge (Sharpe 3.96, 308 trades across 3 years at $63/position).

### When to skip Nautilus and go straight to live

Some patterns can't be validated by either CPVC or Nautilus because their edge depends on execution dynamics (spread management, timing precision, microstructure). These need forward testing:

1. **Patterns with Sharpe < 3 in CPVC** — Nautilus will only make them look worse
2. **Patterns whose entry is the close of a specific candle** — Nautilus bar_execution can't model intra-bar fills realistically
3. **Patterns that fire < 50 times on 200K candles** — too few samples for statistical confidence

### Reference implementation

See `~/.hermes/5m-catchup/nautilus/run_sweep.py` (orchestrator) and
`~/.hermes/5m-catchup/nautilus/sweep_single.py` (single-run worker).

**Cross-reference:** For the complete Nautilus backtest infrastructure,
pitfalls, and the Jul 4 momentum discovery (Donchian breakout outperforming
all reversal patterns), see the `nautilus-backtest` skill.

## Jul 4, 2026: Momentum beats Reversal on 5m BTC

After testing ~50 pattern variants from the CPVC catalog through Nautilus:
- Only `ct_early_rev_trap` survived with positive Sharpe (3.96)
- All climax, doji, marubozu, N-push, and VWAP patterns failed

Building a Donchian breakout from first principles (NOT from CPVC catalog)
revealed the paradigm gap:
- Momentum breakouts capture the fat tail of BTC 5m moves (2-5%)
- At 1:5 R:R (SL=0.5%, TP=2.5%), Sharpe 3.73 with 107 trades over 3yr
- Avg winner pays 9.6× the avg loser in dollar terms
- Volume filter actively harms momentum (Sharpe -0.23 vs 3.38 without)

Full results: `nautilus-backtest` skill → `references/sweep-results-jul4.md`
