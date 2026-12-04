# Near-zero risk-denominator events (R explosions) in CPVC event backtests

Found in the KZ CPVC event-engine audit, Oct 2026
(`~/.hermes/data/futures/cpvc_spread_audit_clean.py` is the reference runner).

## The pathology

When the stop sits AT the level the signal bar just crossed — e.g. a
breakout-follow entry at the cross bar's close with the stop back at the
prior-day high — the R denominator `sd = |stop − entry|` collapses to
~0.03–0.25×ATR. Per-event R = PnL/sd then explodes: the audit found events of
+9,986R and −27,356R. A certified "+1.27R mean per event" config dissolved
entirely into denominator noise once the events were inspected.

## Rules

1. Enforce an sd floor: drop events with `sd < 0.25×ATR` (sensitivity-test at
   0.5). Expect ~5–10% of events to die in level-crossing event designs.
2. Drop pathological events from BOTH arms of any A/B comparison. They add
   near-symmetric noise: rankings stay superficially stable (Spearman 0.94+)
   while individual config means swing by whole R points.
3. Report the sd/ATR distribution (p1/median) alongside any per-event R mean.
4. This is event-DEFINITION contamination, not a fill-convention issue — it
   poisons both honest and optimistic fill models equally.

## Relationship to the fill-convention incident

The same audit confirmed CPVC spread statistics (PBO, OOS rank, best-config
identity, %-splits-positive) are robust to the kz_env stop-price-vs-next-open
convention when stops are wide (≥1 ATR): the convention gap was ~0.02–0.05R vs
0.30R for the kz trail0.05 rule, which triggered intrabar on 96% of exits.
Wide stops + TP/MTM-heavy exit mass = low convention sensitivity.