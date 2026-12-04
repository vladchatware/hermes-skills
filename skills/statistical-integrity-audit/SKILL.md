---
name: statistical-integrity-audit
description: Use when fills diverge from backtest or a bug is found.
version: 1.0
author: hermes
license: internal
metadata:
  hermes:
    tags: [backtesting, validation, audit, trading]
    related_skills: [trading-strategies, cpvc-backtesting, calibrated-signal-research]
---

# Statistical integrity audit (bug → delta → blast radius)

Trust doctrine: **"if we have bugs in there, our entire reports cannot be trusted."**
A suspected flaw anywhere in a research/backtest stack invalidates every derived
number until re-graded. This is the audit procedure — developed through the
kz_env fill-convention incident (Oct 2026), where one silent default
(`o5=None` → stop-price fills instead of next-open) propagated through 8
consumer scripts and every certified trail number.

## When to Use
- Live PnL diverges from backtest expectations beyond slippage.
- A bug found anywhere in a shared engine/caches/consumers chain.
- A certified number cannot be traced to its convention/assumptions.
- Any suspicion at all — audit first, interpret never before the parity gate.

## Procedure

1. **Archive, never delete.** Poisoned caches/artifacts get renamed/archived
   (`*_POISONED`, `.bak-<date>`). Retractions are dated CORRECTION entries
   appended to the ledger (RESULTS.md) — never overwrite history.

2. **Fix at engine level, not script discipline.** The engine must RAISE on the
   ambiguous path (e.g., missing explicit fill convention) so the silent default
   cannot recur. Script-level "remember to pass X" discipline is how the
   incident happened.

3. **Label-parity gate before any rescore.** Reproduce a known reference
   bit-exactly through the patched engine and report max abs diff (target ~1e-12
   or better). No honest number is trusted until the engine is proven
   bit-faithful to itself on the reference path.

4. **Quantify the delta at the source.** Recompute ONE flagship certified
   number under the honest convention. That single number (e.g., holdout
   +0.12 → −0.20, ~0.32R/trade optimism) anchors every downstream
   re-grade. Report certified vs honest side by side.

5. **Blast-radius sweep.** Grep every consumer of the poisoned quantity
   (function names, cache files, derived stats). Classify each derived
   artifact into exactly one bucket:
   - **dies** — conclusion reverses under honest convention (retract explicitly)
   - **re-grade** — recompute against an honest same-convention baseline
   - **survives** — provably convention-insensitive (state WHY)
   - **flag-not-rerun** — conditional/unused; note, don't burn compute

6. **Same-convention re-grading.** Second-order bug class: comparisons done
   mixed-convention (policy honest vs baseline poisoned). Any delta claim must
   be recomputed with BOTH sides on the honest convention — mixed deltas are
   not conservative, they're just wrong (may under- or over-state).

7. **Uniform-bias reasoning — predict survivors before rerunning.** A bias
   applied uniformly across configs preserves *rankings* (rank corr, PBO,
   direction-flip counts, relative contrasts) but shifts *absolute levels*
   (money, pass bars vs absolute thresholds). State the prediction, then
   verify (e.g., rank corr 0.94–0.99 confirmed spreads survived; absolute
   "passed the gate" claims died). Non-uniform bias = everything re-runs.

8. **Separate pre-existing flaws found mid-audit.** Bugs discovered during the
   audit that predate/independent of the incident (e.g., near-zero risk
   denominator → R explosions) get their own root-cause, their own standard,
   their own ledger entry. Never fold them into the incident damage — that
   conflates blast radius and hides causes.

9. **Null-design check for permutation controls.** A "hot" permutation null is
   FIRST a null-design artifact hypothesis, not leakage: the permuted process
   must match the real process's selection characteristics (selection fraction,
   blocking, subset rarity). Diagnose before interpreting.

10. **Ledger + verdict.** Dated CORRECTION/ADDENDUM entries with numbers, not
    prose. Explicitly revoke any "banked" claims. Deliver verdict with a
    figure (the operator reads figures, not tables).

## Execution delta (market spread) verification

Statistical integrity proves the backtest computes honestly; the execution
delta proves the market's spread/slippage still leaves the honest edge alive.
Independent gates — a strategy can pass one and die on the other.

1. **Instrument the live path first.** A clean forward fill logger (e.g., the
   fwd watcher) records, per trade: intended trigger price, actual fill price,
   timestamps. No live-δ analysis exists without this log — it is the only
   clean instrument; backtests can't self-certify fills.

2. **Match trade-by-trade, not aggregate.** Replay the same bars/decisions
   through the honest engine and pair each live fill with its backtest
   counterpart (timestamp-keyed). Aggregate PnL diffs hide tail exits.

3. **Decompose the gap.** backtest R − live R = fill-convention gap + real
   spread/slippage. Convention gap is what the honest replay already fixed;
   the RESIDUAL is the market spread — price it per trade in R.
   (Incident example: honest backtest −0.20R/trade, live −0.40R → ~0.2R
   real slippage past the trail, avg −0.27R per live exit.)

4. **Segment by exit speed.** Fast exits (bar-1 triggers, 96% of ours) eat
   the worst fills. Correlate slip with hold speed — if fast-exit slip alone
   exceeds the honest per-trade edge, the rule is dead even with perfect
   statistics. (FAST −0.43R vs SLOW −0.38R, corr(speed, slip) +0.26.)

5. **Small-n discipline.** Live samples are tiny (27 exits). Sign and
   magnitude-of-order conclusions only; a corr of +0.26 on n=27 is noise,
   not structure. Keep the watcher running — the forward test is the only
   clean fill-quality instrument.

6. **Decision rule.** If real slippage ≥ honest edge per trade → strategy
   dead regardless of statistical integrity. Execution delta is a gate with
   veto power, not a reporting footnote.

## Pitfalls
- **Two deltas, never conflate**: the *validation delta* (certified vs honest
  replay — a bug artifact, see step 4) and the *execution delta* (honest
  replay vs live fills — the market spread, see section above). Reporting one
  as the other misprices both.
- **Silent fallback defaults** in shared engines propagate everywhere at once —
  the primary incident mechanism.
- **Caches outlive the bug**: every cached derived quantity computed under the
  poisoned convention must be regenerated or archived, never mixed with honest.
- **Cert scripts in /tmp die** — persist every certification script; an
  un-reproducible cert is uncertified.
- **Dict-equality config matching** breaks when the dict includes result
  values — compare config keys only.
- **Verification layering**: parity gate (engine) → convention audit (scripts)
  → same-convention re-grade (comparisons) → live reconciliation (fills). Each
  layer has its own failure mode; passing one says nothing about the next.
- **Live vs backtest decomposition**: after convention repair, residual live
  divergence = real slippage/microstructure — quantify separately (it's
  information about execution, not about the bug).

## Worked example
kz_env o5 fallback incident: parity 6.97e-14 → honest rescore (holdout
+0.1217 → −0.1989; every year flips) → 8 consumers grepped → trail edge dies,
time-stop re-graded (+0.0167 mixed → +0.0365 same-convention), CPVC spreads
survive (rank corr 0.94–0.99), pre-existing sd-pathology split out. Full
details: `trading-strategies/references/fill-convention-cpvc-audit.md` (in the
trading-strategies skill) and RESULTS.md CORRECTION entries.
