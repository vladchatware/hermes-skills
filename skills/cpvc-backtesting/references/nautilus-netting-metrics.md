# Nautilus NETTING Metrics and Temporal Validation

Use these checks whenever CPVC candidates are confirmed with NautilusTrader `BacktestEngine`.

## NETTING position extraction

With `OmsType.NETTING`, repeated flat/open cycles can reuse one `PositionId`. Completed round trips may live in `engine.cache.position_snapshots()` rather than `positions_closed()`.

Robust extraction:

```python
positions = [p for p in engine.cache.position_snapshots() if p.is_closed]
positions.extend(engine.cache.positions_closed())
seen = set()
closed = []
for p in positions:
    key = (str(p.id), p.ts_opened, p.ts_closed)
    if key not in seen:
        seen.add(key)
        closed.append(p)
```

If account balance changed but the report shows zero trades, inspect snapshot counts before concluding no execution occurred.

## Commission accounting

`Position.realized_pnl` is already net of commissions in NautilusTrader. Do not subtract commissions again when calculating net PnL.

If gross PnL is needed:

```python
net = float(position.realized_pnl.as_double())
fees = sum(float(m.as_double()) for m in position.commissions())
gross = net + fees
```

Reconcile `sum(net)` against ending balance minus starting balance. A mismatch indicates extraction, open-position, or accounting defects.

## Binance candle boundary timing

Some kline databases encode `anchor_close_ms == next_bar_open_ms`. Equality is causal when execution uses the next indexed bar. Reject only if:

- `execution_index != anchor_index + 1`, or
- `anchor_close_ms > execution_open_ms`.

Using `>=` incorrectly rejects valid contiguous candles.

## Fold-end lifecycle

Submitting `close_all_positions()` in `on_stop()` is too late for the bar matcher to fill the order. Supply one liquidation-only bar beyond the tradable fold and submit the fold-end exit before that bar. Verify after every fold:

- zero open positions;
- zero open orders;
- no order rejections;
- position count agrees with entry/exit lifecycle counts;
- account delta agrees with extracted net PnL.
