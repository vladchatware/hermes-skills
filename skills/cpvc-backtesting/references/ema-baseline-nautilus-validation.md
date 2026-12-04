# EMA baseline validation: lifecycle and execution lessons

Use a simple EMA crossover as a falsifiable baseline before adding filters or foundation-model signals.

## Minimal screen

- EMA pairs: 5/20, 10/30, 20/50.
- Signals form only on completed candle `i`.
- Earliest execution is bar `i+1`.
- Compare next-bar market with a one-bar limit at the signal close.
- Catastrophic stops: none, 2 ATR, 3 ATR; opposite crossover is the normal exit.
- Use full recursive EMAs seeded once from history. Never recompute from only `period+2` recent observations.
- Full history, four chronological folds, purge at least the longest feature lookback, and embargo adjacent boundaries.
- Charge fees on every fill and adverse slippage on market entry/exit.
- Report fold PnL, PF, trade count, IC, and ICIR. A small grid with no survivors ends the strategy class; do not expand into a parameter sweep.

## Nautilus confirmation pitfalls

### NETTING snapshots

Nautilus can reuse one PositionId across many flat/open cycles. Completed trades may live in `cache.position_snapshots()` rather than `positions_closed()`. Extract closed snapshots and deduplicate by `(position_id, ts_opened, ts_closed)`.

`Position.realized_pnl` is already net of commissions. Do not subtract commissions again. Reconcile summed realized PnL to account-balance change.

### Final-fold liquidation

`on_stop()` is too late to submit a market liquidation because no future bar remains to fill it. Reserve real bars at each fold edge: one to submit forced liquidation and another to fill it. If one-bar limit cancellation is asynchronous, reserve additional bars and verify zero open positions/orders after every fold.

### Limit partial-fill dust

Probabilistic bar fills can partially fill a minimum-size order. Example: a 0.001 BTC entry can leave 0.00024 BTC, below the modeled Hyperliquid minimum quantity, so a normal flatten order cannot be submitted. Treat any dust/open position as a lifecycle failure, not as a valid result. Report open-position ID, side, quantity, and opening timestamp. Validate market and limit execution paths separately; do not silently waive the limit-path defect.

### Completion gate

A fold is valid only when:

- zero open positions;
- zero open orders;
- no rejected protective/exit orders;
- entry/exit lifecycle counts reconcile;
- trade PnL reconciles with account balance.

Only after CPVC and clean Nautilus folds may the candidate move to Hyperliquid testnet. Mainnet remains the control until testnet validates fills and reconciliation.
