# Fee-Aware Wick Sweep — Jun 22, 2026

## Context

After the realism-stack validation (Jun 22) revealed the old fantasy CPVC inflated Sharps by 800%+, the Rust `cpvc-worker --batch` mode was re-run with realistic fees (`--fee-pct 0.0431`) for the climax wick patterns. The Rust worker was also patched Jun 22 to add slippage (0.01% entry, 0.02% SL exit, 0.005% TP exit) and differentiated fees (0.0431% taker entry/SL, 0.014% maker TP).

## What changed vs the zero-fee sweep

| Pattern | 0% fee best Sharpe | 0.0431% fee best Sharpe | Hit (%) | 
|---|---|---|---|
| `cx_wr0_05_sl0.10tp0.13` | 45.22 | 12.74 | -72% |
| `cx_wr0_05_default` | 34.78 | 19.10 | -45% |
| `cx_wr0_10_sl0.15tp0.20` | 31.24 | 15.48 | -50% |
| `cx_wr0_15_default` | 24.11 | 12.03 | -50% |
| `cx_wr020_overlap_sl0.30tp0.40` | 21.31 | 15.11 | -29% |

The tighter the SL/TP, the harder fees hit. The `sl0.10tp0.13` combo lost 72% of its Sharpe — fees consume 0.086% of a 0.13% TP.

## Top fee-aware variants by base pattern

### cx_wr0_05 (5% wick threshold)

| Variant | Sharpe | WR | Calls | SL | TP |
|---|---|---|---|---|---|
| `cx_wr0_05_RDN_london` | 24.58 | 94.2% | 479 | 0.15 | 0.22 |
| `cx_wr0_05_day_sl15` | 23.84 | 94.1% | 1267 | 0.15 | 0.225 |
| `cx_wr0_05_RDN_sl15` | 21.49 | 92.7% | 839 | 0.15 | 0.225 |
| `cx_wr0_05_RUP_sl15` | 21.37 | 91.9% | 867 | 0.15 | 0.225 |
| `cx_wr0_05_london_sl15` | 21.21 | 92.1% | 1263 | 0.15 | 0.225 |
| `cx_wr0_05_default` | 19.10 | 91.1% | 2256 | 0.15 | 0.22 |

Best general-purpose: `cx_wr0_05_day_sl15` (session-agnostic, no regime filter).

### cx_wr0_10 (10% wick threshold)

| Variant | Sharpe | WR | Calls | SL | TP |
|---|---|---|---|---|---|
| `cx_wr0_10_sl0.20tp0.27` | 17.66 | 89.1% | 3741 | 0.20 | 0.27 |
| `cx_wr0_10_sl0.15tp0.20` | 15.48 | 90.9% | 3741 | 0.15 | 0.20 |

### cx_wr0_15 (15% wick threshold)

| Variant | Sharpe | WR | Calls | SL | TP |
|---|---|---|---|---|---|
| `cx_wr0_15_day_sl20` | 16.41 | 87.6% | 2959 | 0.20 | 0.30 |
| `cx_wr0_15_sl0.20tp0.27` | 15.13 | 87.4% | 5188 | 0.20 | 0.27 |

### cx_S_rm1_5_wr0_15 (short-side 15% wick)

| Variant | Sharpe | WR | Calls | SL | TP |
|---|---|---|---|---|---|
| `cx_S_rm1_5_wr0_15_sl0.20tp0.30` | 18.38 | 88.5% | 1649 | 0.20 | 0.30 |
| `cx_S_rm1_5_wr0_15_sl0.30tp0.40` | 16.35 | 85.3% | 1649 | 0.30 | 0.40 |

### cx_wr020_overlap (London-US overlap, volume confirm)

| Variant | Sharpe | WR | Calls | SL | TP |
|---|---|---|---|---|---|
| `cx_wr020_overlap_sl0.30tp0.40` | 15.11 | 85.2% | 879 | 0.30 | 0.40 |

## Cross-session survivability

The `cx_wr0_05_day_sl15` variant passes the manager's S15/WR85 gate. It session-agnostic (no session suffix), so it fires in any market window. The regime-restricted variants (`_RDN_*`, `_RUP_*`, `_london`) have higher Sharpe but lower call counts and only fire in their specific conditions.

## What collapsed under fees

- `cx_b80_*` (body-to-range) — all below S15 now
- `cx_n4_*`, `cx_v20_*`, `cx_rm*` — fees gut them, none above S12
- `cx_wr0_20` (20% wick) — best was S11.80 WR79.6%, below gate
- `cx_L_*` variants — mostly below S11
- Tight SL/TP combos (0.10/0.13, 0.10/0.15) — 60-72% Sharpe reduction

## Key takeaways

1. Fee-aware numbers are directionally correct but still lack slippage (added to Rust worker after these runs — requires rebuild + re-sweep for final validation).
2. The optimal SL/TP shifted wider (from 0.10/0.13 to 0.15/0.225 or 0.20/0.27) once fees were factored in — the tightest combos are never optimal with real costs.
3. `cx_wr0_05_day_sl15` is the strongest fee-aware pattern found: S23.84, 94.1% WR, 1267 calls, session-agnostic.
4. The old 0% fee rankings were dangerously misleading — S45.22 → S12.74 is a -72% hit.

## Final full-realism numbers (slippage + differentiated fees, Jun 22)

After the Rust worker was patched to include slippage (0.01% entry, 0.02% SL, 0.005% TP) and differentiated fees (0.0431% taker entry/SL, 0.014% maker TP), the numbers IMPROVED vs the flat 2×taker model. The maker rebate on TP exits (~90% of trades at 94% WR) more than compensates for slippage.

| Pattern | Flat 2× | Full realism | Delta |
|---|---|---|---|
| `cx_wr0_05_RDN_london` | S24.58 | **S26.77** | +9% |
| `cx_wr0_05_day_sl15` | S23.84 | **S25.60** | +7% |
| `cx_wr0_10_sl0.15tp0.20` | S15.48 | **S21.16** | +37% |
| `cx_wr020_overlap_sl0.30tp0.40` | S15.11 | **S17.67** | +17% |
| `cx_S_rm1_5_wr0_15_day_sl20` | S18.38 | **S25.56** | +39% |

**Lesson:** The flat 2×taker model systematically under-estimated performance for high-WR patterns. The correct HL fee structure (taker entry/SL, maker TP) produces materially different rankings. Always use `--fee-pct 0.0431` AND the slippage-patched Rust worker for deployment decisions.
