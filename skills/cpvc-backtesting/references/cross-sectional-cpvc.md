# CPVC on cross-sectional data (no time axis)

Standard CPVC groups contiguous *time* blocks. Many model tasks have no time series at
all — the label is a property of an item (a contract pair, a document, a record), not of
a moment — so the N=6 contiguous-day skeleton has to be replaced, not faked.

## Two grouping axes, both required

1. **Vintage** — order the clusters (events, feeds, batches) by their start date and cut
   6 contiguous date groups. Purge rule: drop train rows whose *family* also appears in
   the test groups. Without that purge a recurring template (e.g. the same rate-cut
   ladder reappearing in a later vintage) lets the model memorise the fact instead of
   the rule.
2. **Cross-sectional** — cut 6 contiguous groups of the *families* themselves.

Run both and require agreement. If the vintage split looks better, suspect
template leakage rather than genuine generalisation.

## Verify the combinatorial properties before trusting any output

```
N=6, k=2                     -> C(6,2) = 15 splits
each unit tested in exactly 5 splits
train ∩ test = ∅ in all 15
```
These are cheap asserts; a "CPVC" that fails them is a 4-block smoke test.

## Effective n is clusters, not rows

State it explicitly. A 1,510-row dataset drawn from 50 events and 63 families has an
effective sample size of ~50-63. A held-out set covering only 2 families measures those
two families, not the population — a comparator that scored precision 0.965 on a
2-family holdout scored 0.56 accuracy on the 63-family corpus. Report the cluster count
next to every metric.

## PBO is coarse at these sizes — calibrate it

Measured on **pure noise** (15 splits × 24 configs, synthetic ranks): PBO read **0.67**,
not 0.50. Do not treat 0.55-0.70 as evidence of overfitting, and do not treat a single
PBO number as a verdict. Carry two companions:

- **IS→OOS degradation** of the split-wise IS-best config: `mean(IS_best - OOS_best)`.
  Interpretable in the metric's own units; ~0.50 balanced accuracy means the in-sample
  winner is a coin flip out of sample.
- **20th percentile of OOS** across splits as the selection statistic. The mean is
  exactly what hides the fold that collapses.

## Compute pattern that makes a 48-config fuzz affordable

- Compute the SVD basis **once per (split, geometry filter, variant)** and reuse it
  across λ and decision threshold. λ does not change the basis.
- Fit in the reduced space (k=256 is plenty), map back with `w_raw = P @ w_z`.
  Centering is safe: for a two-option decision the offset cancels between options.
- 2 schemes × 15 splits × 48 configs ran in **97 s** on CPU this way.

## Worked outcome (2026-11-10, implication extractor)

```
time   PBO 0.80   IS->OOS degradation 0.509   best q20 0.475
family PBO 0.80   IS->OOS degradation 0.495   best q20 0.548
```
No λ, no token-overlap filter, no threshold-gap filter, no feature variant survived.
Agreement between the two schemes on "everything dies" is what makes that a result
rather than a tuning failure.
