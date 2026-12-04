# Glossary — eth-subexp-sat

**#k-SAT / #F** — exact count of satisfying assignments of a k-CNF. The paper's algorithm computes it exactly, not approximately.

**ETH (Exponential Time Hypothesis)** — 3-SAT requires 2^{Ω(n)} deterministic time (Impagliazzo–Paturi 2001). Refuted by the main theorem (count > 0 decides SAT in 2^{o(n)}).

**SETH** — strengthening: some fixed k needs 2^{(1−ε)n} for every ε. Also refuted.

**Gap-ETH** — no 2^{γn} algorithm distinguishes satisfiable from every-assignment-violates-≥δ-fraction (m = O(n)). Refuted: exact counter solves the promise problem.

**NSETH** — nondeterministic version: no 2^{(1−ε)n} nondeterministic algorithm certifies k-CNF unsatisfiability. Refuted.

**#ETH** — counting version of ETH: exact #3-SAT needs 2^{Ω(n)}. Refuted directly by the counting algorithm.

**OVC (Orthogonal Vectors Conjecture)** — no N^{2−ε}·poly(d) algorithm finds an orthogonal pair among N Boolean vectors of dim d. NOT refuted (SETH⇒OVC but not conversely); still supports LCS/regex-matching lower bounds.

**ρ(n)** — the running-time exponent: n(log log n)²/√log n = n/(log n)^{1/2+o(1)}. Note n/√log n appears in bounded-density + tensor-contraction versions (not the Lean-checked one).

**2^{o(n)}** — subexponential but superpolynomial; the class the algorithm lives in. Why it's NOT P=NP.

**Bounded-occurrence formula** — every variable occurs ≤ B times; the base setting. General formulas reduced to this via sparsification.

**Sparsification lemma** — splits satisfying assignments across ≤ poly(n,σ^{-1})·2^{σn} formulas with ≤ B = O_k((σ^{-1}log(2/σ))^{k−1}) occurrences per variable; counting-preserving version (DHMTW App A) keeps them disjoint.

**Tovey implication cycle** — (¬x₁∨x₂)∧…∧(¬x_s∨x₁) forcing all copies of a split variable to agree, giving each copy exactly 3 occurrences (used to reach the 3-occurrence setting).

**Replacement form L_{f,v}(T)** — degree-R polynomial linear form ⟨P⃗_{f,v}(T), X⃗⟩ substituting a clause-factor; depends on interpolation parameter T; the engine of degree compression.

**Auxiliary coordinates** — extra components of lifted X⃗ implementing per-clause gadget structure so one variable can serve many factors; where compression actually happens.

**Shared linear measurements y⃗ = Mx** — small set of integer linear functionals of the assignment; fixing them breaks cross-group variable sharing so the sum factors per group. Count r = rank(I−M₀).

**M₀** — auxiliary square rational matrix; interpolating (−1)^j on a short integer interval in commuting permutation matrices gives rank(I−M₀) small + sparse nonzero pattern (few measurements, low degree).

**H(T)** — the interpolated polynomial: sum over assignments of products of replacement forms; H(0) ∝ #F; deg_T H = O(nR).

**Taylor/Hasse coefficients at Q points + Hermite interpolation** — evaluation strategy: few points, several derivatives each, reconstruct H.

**Truncated polynomial arithmetic** — compute mod z^d (and mod 2^ℓ or over Q) so one integer tracks several coefficients; the sum-product workhorse.

**Beigel–Tarui polynomial p_ℓ** — ≡1 (mod 2^ℓ) on even integers, 0 on odd; converts "parity test passes" into a multiplicative factor.

**Parity test** — Σ_{e∈S} v_e(x) = 0 over F₂ on clause-violation bits v_e; accepts assignments violating an even number of clauses in S.

**Expander / Tanner code** — linear code from a graph + local codes; expansion + local distance ⇒ any nonzero codeword has large support. Source of deterministic parity tests.

**Small-bias space** — parity checks nearly balanced on every nonconstant character (Naor–Naor); the Cayley-graph shifts satisfy eq:hash-walsh.

**Method of conditional expectations** — derandomization: repeatedly pick the candidate test minimizing exact count of surviving bad assignments; each pick kills ≥¼ of remaining counterexamples.

**F₂-equation counter (Theorem, Ch05)** — m ≤ cn equations over F₂, degree ≤ k, ≤ (log n)^c monomials each → exact common-zero count in 2^{O_{k,c}(ρ(n))}, poly space.

**ME-regular assignment / sunflower sieve** — internal machinery of the construction (Ch04/Lean): pseudo-random occurrence structure assumed WLOG; sunflower-style pruning of redundant gadget copies. (See Lean tree: SunflowerSieve.lean.)

**CRT machines / Lagrange caches** — Lean-side names for the Chinese-Remainder and Lagrange-interpolation arithmetic subroutines (OAI.Algorithms.SubexponentialSAT namespace).

**MA-SETH** — Merlin–Arthur version of SETH; refuted earlier by Williams 2016 (2^{n/2}·poly unsatisfiability certificates) — precedent for "SETH variants fall."

**Regular resolution** — restricted proof system with unconditional exponential lower bounds; NOT contradicted by the new algorithm (different model).
