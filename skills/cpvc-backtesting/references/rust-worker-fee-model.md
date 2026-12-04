# Rust Worker Fee & Slippage Model (Jun 22, 2026)

The `evaluate_outcome()` function in `src/bin/cpvc_worker.rs` now models realistic transaction costs matching the Python engine.

## Constants

```rust
const SLIP_ENTRY_PCT: f64 = 0.01;   // 0.01% entry slippage
const SLIP_SL_PCT: f64 = 0.02;      // 0.02% SL exit slippage (market)
const SLIP_TP_PCT: f64 = 0.005;     // 0.005% TP exit slippage (limit)
const FEE_MAKER_PCT: f64 = 0.014;   // TP exit maker rebate
```

The taker fee `FEE_TAKER` is passed via `--fee-pct` CLI arg (default 0.0431 for realistic HL rates).

## What the model does vs the old flat 2× taker

| Component | Old model (flat 2× taker) | New model | Impact |
|---|---|---|---|
| Entry price | Candle close, no slippage | `entry_price ± 0.01%` | ~0.01% worse fill |
| Fee on entry | `fee_taker` | `fee_taker` (same 0.0431%) | — |
| SL exit price | Exact SL level | `SL × (1 ∓ 0.02%)` (market slip) | ~0.02% worse exit |
| Fee on SL exit | `fee_taker` | `fee_taker` (same 0.0431%) | — |
| TP exit price | Exact TP level | `TP × (1 ± 0.005%)` (limit slip) | Negligible |
| Fee on TP exit | `fee_taker` | `fee_maker` (0.014% rebate) | **-67% fee** |
| Conflict (SL+TP same candle) | First touched wins | Resolved by candle close | Prevents overcounting wins |

## Why Sharpe went UP with the new model

Counterintuitive: adding slippage should reduce Sharpe, but the differentiated fee model more than compensates. For a pattern with 94% WR:

- Old: every trade pays `2 × 0.0431% = 0.0862%` in fees
- New: 94% of trades exit via TP (maker, 0.014%) and 6% via SL (taker, 0.0431%)
- Average fee = `0.0431% + 0.94×0.014% + 0.06×0.0431% = 0.0589%`
- That's **32% lower** than the old flat model

The maker rebate on TP exits is the dominant factor for high-WR patterns.

## When to use `--fee-pct`

Always pass `--fee-pct 0.0431` when running the Rust worker. Without it, defaults to 0.0 (fantasy mode). Observed impact on `cx_wr0_05_sl0.10tp0.13`: S45.22 → S12.74 after fees + slippage (-72%).

```bash
# Correct usage
./target/release/cpvc-worker --batch cx_wr0_05 --fee-pct 0.0431

# Wrong — fantasy Sharpe
./target/release/cpvc-worker --batch cx_wr0_05
```
