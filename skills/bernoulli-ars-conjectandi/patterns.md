# Patterns & Techniques — Ars Conjectandi

## Equal-Case Weighted Mean
**When to use**: pricing any discrete prospect with known case structure.
**How**: enumerate casus aeque faciles → weight each payoff by its case count → divide by total counts.
**Trade-offs**: exact but silent on hidden structure — wrong the moment "equally possible" is assumed instead of proven.

## Recursive Game Valuation
**When to use**: multi-stage games/trades whose value depends on future resolution.
**How**: find the next decision point; value = Σ (branch probability × branch standing value); recurse.
**Trade-offs**: clean and provably convergent (his no-circularity rule), but state space explodes without symmetry collapse.

## Symmetry Collapse Before Counting
**When to use**: dice/cards/game trees with interchangeable branches.
**How**: group orderings into outcome-classes first; count classes, not permutations.
**Trade-offs**: massive speedup; misclassifying a class is the era's classic error.

## A-Posteriori Estimation (Epistola Pattern)
**When to use**: probabilities unknown a priori; only outcomes observable.
**How**: observe long → p̂ = observed win ratio → propagate through the recursive structure → price/handicap.
**Trade-offs**: works on real (skill) processes but inherits sample-noise and assumes the underlying skill/ratio is STABLE.

## Declared Tolerance + Computable n
**When to use**: before running any frequency-based inference.
**How**: fix the band ε and confidence (moral certainty) FIRST; compute required n; only then observe.
**Trade-offs**: honest but demanding — underpowered studies are exposed by design, not by luck.

## Finite-Difference Tables for Power Sums
**When to use**: summing k-th powers / computing series coefficients.
**How**: build the difference table, extend by addition, read coefficients off the leading diagonal.
**Trade-offs**: mechanical and exact; superseded by closed forms but the table method generalizes where formulas don't.
