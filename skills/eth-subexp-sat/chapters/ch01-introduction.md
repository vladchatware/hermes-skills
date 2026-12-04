# Ch01 — Introduction

> Source: full_text.txt lines 16–530 (abstract, theorem, related work, notation). Distilled 2026-10-28.

## The result

Deterministic algorithm: for fixed k≥2, given k-CNF F (n variables, m clauses) computes **exactly** #F (number of satisfying assignments) in

- time `(n+m)^{O_k(1)} · 2^{O_k(n·(log log n)²/√log n)}` bit operations
- space `(n+m)^{O_k(1)}` bits.

For m ≤ Dn (D fixed constant): exponent improves to `O_{k,D}(n/√log n)`.

Write ρ(n) = n(log log n)²/√log n = n/(log n)^{1/2+o(1)}. Both bounds are 2^{o(n)} — subexponential, still superpolynomial. **Not P=NP.**

Since "#F > 0?" decides SAT, the theorem refutes, **deterministically**:
- **ETH** (3-SAT needs 2^{Ω(n)}) — Impagliazzo–Paturi 2001
- **SETH** (k-SAT needs 2^{(1−o_k(1))n} as k grows)
- **Gap-ETH** (no 2^{γn} algorithm distinguishes satisfiable from ≥δ-far-unsatisfiable) — the exact counter solves the promise problem
- **NSETH** (no nondeterministic 2^{(1−ε)n} algorithm certifies unsatisfiability)
- **#ETH** (exact #3-SAT counting needs 2^{Ω(n)}) — the counter itself is the refutation
- plus the bounded-error *randomized* versions of ETH/SETH/Gap-ETH (algorithm is deterministic).

Does **not** conflict with: unconditional lower bounds for restricted proof systems (e.g. regular resolution). Context: Williams 2016 had already refuted MA-SETH (2^{n/2}·poly Merlin–Arthur protocol for unsatisfiability).

## Where the prior art stood

| Algorithm | Problem | Bound |
|---|---|---|
| Schöning (randomized local search) | k-SAT | (4/3)^n for k=3 |
| PPSZ + Hansen–Kaplan–Zamir–Zwick / Scheder | 3-SAT | O(1.308^n) randomized |
| Jiang–Cai (preprint) | 3-SAT | 1.307031578^n randomized |
| Liu (deterministic) | 3-SAT | 1.32793^n |
| Björklund et al. (CW21) / IMP12 | #k-SAT | poly·2^{n−Ω(n/k)} — the best prior *exact counting* |
| Wahlström | #2-SAT | 1.2377^n |
| Kutzkov | #3-SAT | 1.637^n |

All of the above are 2^{Ω(n)}. The new bound 2^{n/(log n)^{1/2+o(1)}} beats them asymptotically for every fixed k.

## Fine-grained fallout (read carefully)

ETH/SETH were the standard basis for lower-bound "explanations": Clique solution-size dependence, treewidth CSP bounds, Hitting Set/Set Splitting sharpness, edit distance, LCS, DTW, Fréchet, regex matching, graph diameter approximation, dynamic reachability.

The refutation **removes one basis**, but many lower bounds survive under weaker hypotheses that remain open:
- **OVC** (Orthogonal Vectors Conjecture) still supports LCS + regex-matching bounds. SETH⇒OVC, not conversely.
- "CNF-SAT with unbounded clause width needs 2^{(1−δ)n}" — still open (the new theorem fixes k; width growing with n is untouched).
- No unconditional speedups follow for these problems — you need a *reduction from the problem to fixed-width SAT that controls variable count* (Set Splitting with sets of size ≤k is the paper's positive example: one variable per element → subexp in universe size).

**Scope trap to remember:** polynomial blowups in reductions destroy 2^{o(n)} gains. General NP problems do NOT become easy.

## Packaged consequences (Appendix C / corollaries)

- Max-k-SAT: value OPT−εm computable in 2^{O(ρ(n))} (sampling + self-reduction).
- Exact counting in 2^{o(n)}: independent sets, q-colorings (counting-preserving encodings), **perfect matchings** (incl. unweighted bipartite — the case #ETH had pinned via Curticapean), also mean-payoff game and matroid-base counting variants appear in the consequences table.
- Circuit lower bounds: E^NP requires circuits > c·n√log n infinitely often.
- Inversion of Boolean maps with constant output locality n^{O(1)}·2^{O(ρ(n))}.

## Algebraic lineage (who this builds on)

- **Split-and-list** (Williams): partition variables into groups, enumerate partial assignments, combine via fast matrix multiplication. Koivisto's sum–product formulation. Scott–Sorkin: polynomial-valued weights over rings — the paper's truncated polynomial rings echo this.
- **Björklund**: inclusion–exclusion + interpolation for permanent/Hamiltonian counting; **Björklund–Kaski–Williams**: low-degree curves + generalized Kakeya sets to recover polynomial values from few structured evaluations — direct ancestor of the "evaluate at few points, interpolate" step.
- **BGKM23**: Hasse derivatives + Hermite interpolation over finite fields — same recovery principle: compute several Taylor coefficients per evaluation point.
- **Woodruff–Yekhanin** (PIR), **Kopparty–Saraf–Yekhanin** (multiplicity codes): values + derivatives = more information per evaluation.
- **Matrix rigidity** (Alman–Williams AW17, Dvir–Liu): interpolating (−1)^j on an integer interval to build low-rank structured matrices. **The paper interpolates the same (−1)^j on a short interval — now applied to commuting permutation matrices** to get its matrix M₀: rank(I−M₀) bounded ⇒ few shared measurements; sparse nonzero pattern ⇒ low substitution degree.
- **Sparsification** (CALM/DHMTW counting-preserving version): splits #F into ≤ poly·2^{σn} leaves with B = O_k((σ^{-1}log(2/σ))^{k−1}) occurrences per variable.
- **Expander codes** (Tanner; Sipser–Spielman edge construction): the deterministic parity tests are Tanner-code constraints on the violation vector; local code distance + expansion ⇒ any surviving bad assignment violates many clauses. Cayley multigraph with small-bias shifts (Naor–Naor), bipartite double cover.
- **Method of conditional expectations** (averaging): deterministic test selection — pick the candidate test minimizing the exact count of surviving bad assignments; each step kills ≥¼ of remaining nonsatisfying assignments.

## Notation conventions (used throughout the book)

- [s] = {1..s}; 𝟙_{E} indicator; log = natural, log₂ explicit; poly_k(t₁..t_s) = (1+Σt_i)^{O(1)} with constants depending on k.
- Integers: signed binary, O(log(|z|+2)) bits; rationals as (num, den) pairs, bit-length bounds apply to both; space counted in **bits**; arithmetic-op counts distinguished from **bit-op** counts (Appendix B closes the gap).
- Vectors over Q^S are column vectors; 𝟙_U indicator vector; δ_v = coordinate-selection row (δ_v·x = x_v); ⟨p, z⟩ = Σ p_i z_i; [z^j]P = coefficient extraction; deg_X P = total degree in X.
- All polynomial coefficients rational by default; kernels over Q.

## Connects To

- Ch02 for the algorithm preview; Ch03–04 for the machinery; Appendix B for why bit-ops match arithmetic-ops; `math-lean-study` skill for what the Lean formalization certifies (the ρ(n) version).
