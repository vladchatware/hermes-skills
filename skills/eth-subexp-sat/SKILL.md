---
name: eth-subexp-sat
description: "Study skill for OpenAI's 'The Exponential Time Hypothesis is False' (Oct 25 2026 preprint): exact #k-SAT counting in 2^(n/(log n)^0.5+o(1)) time, poly space. Chapter files carry the full argument; ask e.g. /eth-subexp-sat interpolation."
---

# The Exponential Time Hypothesis is False — study skill

**Source:** OpenAI Math Release, Oct 25 2026. Clone @ SHA `7ef5c0cc` (2026-10-28): `~/Projects/math/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/` (paper.pdf + build/*.tex). Pinned copy: `../math-lean-study/references/`. Companion skill: `math-lean-study` (verification method).

**Theorem (main, as stated in the abstract).** For fixed k≥2: deterministic algorithm computes the exact number #F of satisfying assignments of a k-CNF on n variables, m clauses in `(n+m)^{O_k(1)} · 2^{O_k(ρ(n))}` bit operations and `(n+m)^{O_k(1)}` bits of space, ρ(n) = n(log log n)²/√log n. For m ≤ Dn: exponent improves to `O_{k,D}(n/√log n)` (Appendix D, tensor contraction). Since count>0 decides SAT, this refutes ETH (which claims 3-SAT needs 2^Ω(n)); it also kills SETH, Gap-ETH, NSETH, #ETH — all deterministic refutations.

**Consequences packaged in the paper:** Max-k-SAT (OPT−εm) approximation in 2^{O(ρ(n))} via sampling + self-reduction; exact counting of independent sets, q-colorings, perfect matchings in 2^o(n) (counting-preserving encodings); E^NP circuit lower bound > c·n√log n (infinitely many n); constant-locality Boolean map inversion algorithms.

**Critical scope limits (preempting misreads):**
- NOT P=NP: time is still superpolynomial; only subexponential.
- Reductions from general NP problems blow up n, and 2^o(n) does not survive polynomial blowups — no subexp algorithms for general NP problems. Paper says this explicitly.
- SETH-based conditional lower bounds (e.g. quadratic self-attention) fall as *conditional theorems*; no unconditional speedups follow.
- The Lean theorem certifies the weaker exponent ρ(n)=n(log log n)²/√log n = n/(log n)^{1/2+o(1)} (rational interpolation path); the sharper n/√log n needs the tensor-contraction appendix (App. E) and is NOT machine-checked yet. Both are 2^o(n) = ETH-falsifying.

## Status of the claim (as of 2026-10-28)
- Full Lean formalization exists (`lean/OAI/Algorithms/SubexponentialSAT/`, ~900 files): zero `sorry`/`axiom`/`unsafe`/`native_decide`; challenge JSON permits only propext/Quot.sound/Classical.choice. Static audit clean — **compile receipt still owed by anyone**.
- Shepherd group: Impagliazzo, Paturi, Williams — released at their request, no verdict yet.
- Repo QA is imperfect: 3 papers withdrawn Oct 7 (sign error). Trust = compile + expert read, neither done.

## Chapters (all written, study depth)
- [ch01 Introduction](chapters/ch01-introduction.md) — theorem, refuted hypotheses, prior art, fallout, lineage, notation
- [ch02 Technique overview](chapters/ch02-technique-overview.md) — 5-step algorithm, three costs, both extension stages
- [ch03 Counting via summaries](chapters/ch03-counting-via-summaries.md) — design definition, separation lemma, Möbius/Taylor identity, cost formula
- [ch04 Replacement forms](chapters/ch04-replacement-forms.md) — M₀ = V₀f_I(W₀), rows, group balancing, parameter choice
- [ch05 Sparse F₂ counter](chapters/ch05-sparse-f2-counter.md) — p_ℓ indicator, V-truncation, branching, assembly
- [ch06 SAT reduction](chapters/ch06-sat-reduction.md) — Tanner tests, greedy rows, sparse formula, general case
- [App A+B Sparsification & arithmetic](chapters/appendix-A-B-sparsification-arithmetic.md) — disjoint tree, insertion accounting, bit complexity
- [App C+D Consequences & contraction](chapters/appendix-C-D-consequences-contraction.md) — E^NP circuits, local inversion, tensor networks, n/√log n

## Supporting files
- [glossary.md](glossary.md) — every term/hypothesis name
- [patterns.md](patterns.md) — the 10 reusable techniques (P1–P10)
- [cheatsheet.md](cheatsheet.md) — theorem card, pipeline, knobs, evidence status, one-line answers
