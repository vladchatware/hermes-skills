# Nautilus Backtest Realism

## Problem

NautilusTrader's `BacktestEngine()` defaults to `BestPriceFillModel` — fills at exact bar close with zero slippage.
Combined with exchange-level fees (maker 0.01%, taker 0.03%), this produces wildly inflated Sharpe ratios.
A strategy showing S=4.55 in fantasy mode dropped to S=0.32 with realistic costs.

## Mandatory Configuration

Every Nautilus backtest MUST use these settings. No exceptions.

### Instrument fees (inflated to bundle spread + slippage)
```python
instrument = CryptoPerpetual(
    ...
    maker_fee=Decimal("0.0005"),   # 0.05%: 0.01% actual + 0.04% spread/slip buffer
    taker_fee=Decimal("0.0010"),   # 0.10%: 0.03% actual + 0.07% spread/slip buffer
)
```

Rationale: tick-based slippage (`OneTickSlippageFillModel`) = $0.01 for BTC — useless for crypto where slippage is percentage-based (0.02-0.07%). Fee inflation is the simplest correct approach.

### Fill model (probabilistic)
```python
from nautilus_trader.backtest.models.fill import FillModel

engine.add_venue(
    ...,
    fill_model=FillModel(prob_fill_on_limit=0.7, prob_slippage=0.3),
)
```
- `prob_fill_on_limit=0.7`: 70% of limit orders fill when price touches. 30% miss.
- `prob_slippage=0.3`: 30% chance of one-tick adverse fill per execution.
- Both reduce the "perfect fill" bias of default backtesting.

### Gate thresholds
```python
GATE_MIN_TRADES = 30     # Below this = statistical noise
GATE_MIN_SHARPE = 0.5    # With realistic costs, S>0.5 is meaningful
```

## Speed

Nautilus backtests are ~6s each on 5000 bars (Rust logging overhead dominates).
For phase-1 screening of 19K+ configs, this is ~30 hours sequential.
**Use parallel subprocess per family** (each with own DB) to cut to ~2-3 hours.
For larger sweeps, use a custom vectorized backtester for phase 1, then promote only survivors to Nautilus for phase 2 CPVC.

## Verification

To verify the fee/FillModel change is active, compare the same config with and without:
```python
# OLD (fantasy)
maker_fee=Decimal("0.0001"), taker_fee=Decimal("0.0003"), fill_model=None
# → Sharpe inflated 5-15x

# NEW (realistic)
maker_fee=Decimal("0.0005"), taker_fee=Decimal("0.0010"), fill_model=FillModel(0.7, 0.3)
# → Sharpe reflects actual tradability
```

Expected: a config showing S=8 with old settings will show S=0.5-2.0 with new settings.
If the Sharpe barely drops, the edge might be real — promote to CPVC.
