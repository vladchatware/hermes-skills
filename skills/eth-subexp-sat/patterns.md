# Patterns — eth-subexp-sat

Reusable techniques, stripped of SAT specifics. (Study-depth: each pattern names where it appears and what problem shape it fits.)

## P1. Algebraic fingerprint + interpolation recovery
**Shape:** counting/aggregate over 2^n objects that resists direct summation.
**Move:** encode the aggregate as a polynomial H(T) (or H(X⃗)) whose coefficient/value at a special point is the answer; evaluate H at few structured points with fast inner sums; Hermite/Lagrange-interpolate back. Ancestors: Björklund–Kaski–Williams Kakeya curves, BGKM Hasse derivatives, PIR (Woodruff–Yekhanin).
**This paper:** H(T) = Σ_x ∏ replacement forms; Q points × R₀ Taylor coefficients each.

## P2. Degree compression via replacement forms
**Shape:** product of many low-degree factors sharing variables (degree m, sum infeasible).
**Move:** lift variables X → X⃗ with auxiliary coordinates; substitute each factor with a degree-R linear form in X⃗ that agrees with the original at T=0 and stays consistent across occurrences. Effective degree per factor: R ≪ m.
**Cost to manage:** deg_T H = O(nR) sets the number of interpolation points.

## P3. Fix shared measurements to force factorization
**Shape:** sum of products whose factors share variables across would-be groups.
**Move:** condition on few linear statistics y = Mx (r = rank(I−M₀) small). Inside each measurement slice, groups no longer share variables → the sum factors into independent group sums, then multiply and sum over 2^{O(rs)} slices.
**General lesson:** a small-rank "consistency bottleneck" converts global coupling into enumeration overhead.

## P4. Interpolate indicator functions on structured matrices
**Shape:** need a matrix family that is (a) low-rank perturbation of identity, (b) sparse/safe entries.
**Move:** take a polynomial p matching (−1)^j on a short integer interval; evaluate at commuting permutation matrices; p(Π) gives M₀ with rank(I−M₀) = #measurements controlled by the interval length, entry sparsity by degree. Same trick as AW17 rigidity, repurposed algorithmically.

## P5. Truncated rings carry multiple values in one integer
**Shape:** must track a value modulo 2^ℓ plus several Taylor coefficients simultaneously.
**Move:** work in (Z/2^ℓ)[[z]]/z^d: one arithmetic op updates all tracked coefficients; h(y)=y(y−1) vanishes at ≥ℓ copies mod 2^ℓ ⇒ cross-test truncation is sound. General: choose modulus so "bad mass" provably dies.

## P6. Parity tests + expander codes = deterministic soundness amplification
**Shape:** must reject every "bad" object after poly-many cheap checks, deterministically.
**Move:** encode badness as a low-weight vector; Tanner/expander-code constraints force any surviving bad vector to have large support; a final small set of tests (chosen by conditional-expectation averaging, each halving-quartering survivors) catches everything. Replaces the randomized 8n parity tests with the same guarantee.

## P7. Counting-preserving sparsification before heavy machinery
**Shape:** heavy algorithm needs bounded complexity per element; input is dense.
**Move:** partition solution set across many sparse instances (disjointly!), pay 2^{σn} leaves, run heavy algorithm per leaf, add. Keep leaves disjoint so counting = summing, no double-count corrections.

## P8. Local gadget replacement with unique extensions
**Shape:** must normalize structure (clause width, occurrence count) without changing the answer.
**Move:** introduce gate variables whose values are uniquely determined ((¬u∨z)∧(¬v∨z)∧(u∨v∨¬z) for z=u∨v) or forced equal (Tovey cycles). Satisfying assignments biject with extensions ⇒ count preserved exactly. Works for counting, not just decision — uniqueness is the key property.

## P9. Branch on the heavy hitters last-mile
**Shape:** after reductions, a residue of high-occurrence variables breaks the polylog-occurrence invariant.
**Move:** enumerate assignments of the O(n/√log n) most frequent variables; on each branch, every remaining variable sits in polylog many tests. Enumeration cost stays inside the final exponent.

## P10. Optimize at the triple point of three costs
**Shape:** algorithm has several cost centers coupled by free parameters.
**Move:** write total exponent as a function (here: 2^{O(rs)} measurements × per-point cost × #points) and tune jointly (B, R, Q, r, σ) at the saddle. The (log n)^{1/4}·(log log n) choice of R is exactly such a saddle point. (Appendix B does this honestly in bit-ops.)
