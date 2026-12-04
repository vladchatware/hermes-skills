---
name: strategy-claim-audit
description: Use when auditing a trading claim or strategy essay.
version: 1.0.0
tags: [trading, audit, forensics, claims, measurement, public-data]
related_skills: [calibrated-signal-research, prediction-market-trading, statistical-integrity-audit, execution-environments]
---

# Strategy Claim Audit

the operator forwards trading claims constantly — X threads ("this bot makes $810/day"), essays on
market microstructure, "quants do X" pieces — and the ask is always the same in spirit:
*is this real, does it clear cost, and does it fit us?* This skill is the audit, not the build.

**Deliverable shape (non-negotiable):** verdict sentence first, then the measured table(s),
then *where the edge actually is*, then what would falsify it. No menus, no "let me know if
you'd like me to". A claim that cannot be reduced to a measurable link is answered by saying
which link is unmeasurable and why — not by restating the claim in better prose.

## 1. Reduce the claim to a chain of falsifiable links

Every forwarded claim is a chain. Name the links, then kill them one at a time:

| claim type | the links | the measurement that decides it |
|---|---|---|
| "bot makes $X/day" | fills → edge per fill → cost floor → decay | wallet forensics + per-bucket attribution |
| "urgency → fees → security" | fee share of revenue → decay time → hash/validator response | fee-share series + lagged correlations |
| "settlement clock / elastic horizon" | is there a clock → is convergence forced → optimum hold | decay rate k, or terminal date, or nothing |
| "quant does X" | who is paid, by what schedule, for what obligation | live spread vs maker fee per venue |
| "latency / MEV / cross-layer alpha" | who owns the rail → reaction budget → tick floor | RTT + tick/spread/fee floor |

One link failing kills the claim. Do not average a chain.

## 2. Identify the subject properly

Handles are not subjects. Resolve to an address/wallet/contract and prove the mapping:

- profile page HTML → the address that dominates the count (e.g. 45 hits vs singles) →
  confirm via the platform's own leaderboard endpoint keyed on that address (it returns the
  handle back).
- Public read-only APIs beat screenshots. Polymarket: `data-api.polymarket.com/v2/*`
  (activity, positions, user-pnl, leaderboard). Binance: `fapi.binance.com` (klines,
  premiumIndexKlines, fundingRate). Fees: `mempool.space/api/v1/mining/blocks/*`.
  Chain fees/revenue: DefiLlama `/summary/fees/<chain>`. HL: `api.hyperliquid.xyz/info`
  (`metaAndAssetCtxs`, `l2Book`).
- **Reconcile two independent computations** before quoting anything (e.g. cashflow
  `payout + rebates − cost` vs per-bucket attribution summed). Target <0.5% difference;
  a bigger gap means the accounting, not the strategy, is wrong.

## 3. Decompose on the axis that can kill it

Never report a single aggregate number. The verdict usually lives in one cell:

- **price bucket** (1-5¢, 5-20¢, mid, 90-100¢) — reveals a barbell hidden by an average;
  the middle of a book is normally the adverse-selection tax that funds the tails.
- **time-to-event** (to resolve, to expiry, to funding) — reveals whether a "clock" exists.
- **venue, and fee schedule per venue** — the same strategy is +EV or −EV purely on schedule.
- **per-market and per-day P&L distribution** — winners/losers, median market, top-3
  concentration (certification wants top-3 <50% of net).

## 4. The four gates (apply all four; each has killed a claim this library has seen)

1. **Fee floor.** Gross edge must exceed `2 × round-trip cost` (the delusion battery) *before*
   any t-stat is quoted. House model 5bp/side; measured HL taker 4.5bp / maker 1.5bp; Binance
   futures 5.0/2.0bp; Polymarket maker 0 with taker up to 1.56% at 50-50.
2. **Tick floor.** A 1¢ tick on a 50¢ contract is 200bp; if the mispricing is smaller than the
   tick, no model and no latency helps. Wide tick *relative to the underlying's short-horizon
   vol* is a real edge source (Polymarket binaries); sub-tick dislocations are untradeable.
3. **Clock.** Hard/dated convergence → hold to terminal, no forecast needed. Soft decay →
   measure k and hold ~1.81 half-lives (`calibrated-signal-research`,
   `references/settlement-clock-and-horizon.md`). No convergence at all → it is a carry or
   directional position, stop calling it a spread.
4. **Obligation.** Who is *forced* to trade, and are you the one being paid to take it? A
   "settlement timestamp" only creates a clock if some participant must act on it (funding
   stamps are clamp-decoupled on Binance and create nothing; expiry, resolution, withdrawal
   halts and roll dates do).

## 5. Verdict template

```
VERDICT: <one sentence, e.g. "real, verified, and already dying">
VERIFICATION: <subject id, sample span, n>
LIFETIME / AGGREGATE: <the honest number, and where the quoted number came from>
DECOMPOSITION: <the table that explains it>
WHERE THE MONEY ACTUALLY IS: <the cells, with ROI>
WHAT KILLS IT: <decay, capacity, cost, permission gate>
FALSIFIER: <what would overturn this>
```

State base rates explicitly ("the one seconds-band lag I could measure came out at 0"). A
null result is the deliverable, not a failure.

## 6. Pitfalls

- **Zero-value redemption records inflate win rates.** Platforms emit a REDEEM row for the
  *losing* side with `usdc_size = 0`. Build the win set from `usdc > 0` only, or a 2%-win
  strategy looks like 28%.
- **Cursor-only pagination.** `offset` is rejected on Polymarket v2 activity; follow
  `next_cursor`. Unit confusion is worse: platform `volume` may be *shares* — use
  `volume_usdc` for dollars.
- **Leaderboard PnL can be stale/partial.** A handle showed −$49 all-time while the activity
  feed reconciled to +$12.6k over 23 days. Trust `user-pnl` + activity cashflow, and say which
  source you used.
- **Overlapping forward windows inflate t-stats.** 1-minute events with 60-minute forward
  returns carry ~1/60 of the independent sample their `n` implies. Deflate before quoting
  significance (law 14 in `calibrated-signal-research`).
- **Essays invert signs.** "Deposits halted → local price at a discount" is backwards: a
  blocked *deposit* rail removes supply and produces a premium; a blocked *withdrawal* rail
  traps coins and produces the discount. Check which rail is shut before pricing the trade.
- **Rail-closure premia are usually permission-gated.** The thing that creates the premium
  (residency, KYC, a bank account, a local entity) is exactly what you would need to trade it.
  If you could cross the rail, arbitrage would already have closed it — so those trades belong
  to locals, not to a Bangkok-based solo book.
- **Do not size off an unproven premise.** Every gate is sequential: schedule → clock →
  obligation → cost → size. Skipping ahead is how an essay becomes a position.

## 7. Case studies with the measured numbers

`references/case-studies-2026-11.md` — the full audit set from 2026-11-10: the Polymarket
5m market-maker forensics (barbell decomposition, decay), Bitcoin fee share of miner revenue,
Solana vs Hyperliquid fee economics and HL's negative base-tier MM, the quarterly/perpetual
clock tests, the BTC 1m mean-reversion event study, and the latency budget. Use these as base
rates before re-deriving anything from scratch.
