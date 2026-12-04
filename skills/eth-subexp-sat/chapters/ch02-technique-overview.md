# Ch02 — Technique overview

> Source: full_text.txt lines 530–1675. Distilled 2026-10-28. This is the whole algorithm in preview form; Ch03–06 give the formal versions.

## Setting and strategy

Bounded-occurrence setting: F = k-CNF, every variable occurs ≤ B times, n variables. Plan: write #F as a **sum over groups** of products of low-degree polynomials; make the sum **factor** per group by fixing a few "measurements"; evaluate each group-sum fast at chosen points; **interpolate** the count back.

ρ(n) := n(log log n)²/√log n.

## Step 1 — A direct polynomial for the count

Each clause e gets its satisfaction indicator Φ_e(x) = 1 − ∏_{i∈e}(1−x_i) (for positive literals; dual for negatives). Then

    #F = Σ_{x∈{0,1}^n} ∏_{e} Φ_e(x).

Naive expansion: ∏ has degree m ≈ Bn, summing costs ~3^n terms — hopeless. The product doesn't factor because clauses *share variables*.

## Step 2 — Replacement forms: degree compression

Replace each occurrence's linear factor x_i (or (1−x_i)) by a **degree-R polynomial linear form** in a lifted variable vector X⃗ = (X_1..X_n, auxiliaries):

    L_{f,v}(T) = ⟨P⃗_{f,v}(T), X⃗⟩,   deg_{X⃗} ≤ R.

Constraints that make the magic work:
1. **Consistency**: every form reading variable i agrees on X_i — shared coordinates enforce global assignment consistency.
2. **Value preservation at T=0**: the product of replacements equals ∏Φ_e exactly at T=0 (up to known normalization), so #F = coefficient data of H(T) := Σ_x ∏_e L_{e,v_e}(T) at T=0.
3. **Low degree**: deg_T H = O(nR), so only O(1 + nR/Q) Taylor coefficients per evaluation point are needed — Q = number of points.

The auxiliary coordinates are where compression lives: clause-specific gadgets let one variable's coordinate serve many clause-factors "in parallel," collapsing effective degree from Bn to ~R per factor.

## Step 3 — Where the evaluation points come from: measurement fixing

Direct summation still doesn't factor. Fix **shared linear measurements** of the assignment: integers y_1..y_r, r = rank(I−M₀) — small (≈ √log n scale after parameter choice). Conditioning on y⃗:

    Σ_x ∏_e L_e = Σ_{y⃗} ∏_{groups g} ( Σ_{x: Mx=y⃗, x∈group-domain} ∏_{e∈g} L_e )

Each inner sum factors over groups — contributors never share variables across groups after the measurement is fixed. Cost: 2^{O(r·s)} measurement vectors × fast group sums.

## Step 4 — Fast group sums at many points

For each group (small variable support), precompute its contribution as a function of (T, y⃗) at Q well-chosen points using **truncated polynomial arithmetic** (mod z^d, working over Z/2^ℓ or Q): arithmetic-progression stepping, tiny FFTs per group. Total: near-linear in total occurrence count, ×Q points, ×2^{O(rs)} measurements.

## Step 5 — Hermite interpolation recovers #F

H(T) has degree O(nR). From Q > nR/R₀ evaluation points, each yielding R₀+1 Taylor coefficients (value + derivatives via Hasse derivatives), **Hermite interpolation** reconstructs H's coefficients; read off H(0) (= #F, normalized). Choice R ≈ (log n)^{1/4}·(log log n) balances: replacement degree vs interpolation degree vs measurement count → total 2^{O(ρ(n))}.

## The three costs (why the exponent is what it is)

1. **Measurement enumeration**: 2^{O(rs)}, r = rank(I−M₀) small by the permutation-matrix interpolation.
2. **Replacement degree / evaluation**: (points × coefficients × group-sum cost), driven by R and occurrence structure.
3. **Interpolation**: degree O(nR) ⇒ O(nR/R₀) points, each cheap because groups are small.

Tuning (B, R, Q, r, σ) jointly gives 2^{O(n(log log n)²/√log n)} in the bounded-occurrence case; with m ≤ Dn the sharper n/√log n appears via tensor contraction (App D, NOT in the Lean theorem).

## Extension to general #k-SAT (the two-stage path)

**Stage 1 — weaker algorithm:** disjoint sparsification (App A) → ≤ poly_k(n,σ^{-1})·2^{σn} leaves G, each ≤ B occurrences/variable; 3-CNF-ize long clauses via binary OR gates ((¬u∨z)∧(¬v∨z)∧(u∨v∨¬z), count-preserving bijection, O(k) gates/clause); Tovey implication cycles (¬x₁∨x₂)∧…∧(¬x_s∨x₁) force copy agreement → every copy in exactly 3 clauses. Bounded-occurrence algorithm per leaf, sum. σ ≈ (log n)^{−1/(2k)} → 2^{O(n(log log n)^{k+1}/(log n)^{1/(2k)})} = 2^{o(n)}.

**Stage 2 — faster algorithm (the sharp ρ(n)):** sparsification with σ ≈ ρ(n)/n only guarantees B = (log n)^{O_k(1)} — copying would blow the variable count. Fix: convert each leaf to **O(n) sparse polynomial equations over F₂** (parity tests on clause-violation bits) whose common zeros = satisfying assignments, then run the **F₂-equation counter** (Ch05/Thm: m ≤ cn equations, ≤ (log n)^c monomials each, degree ≤ k → exact zero-count in 2^{O_{k,c}(ρ(n))}).

Randomized test construction (illustration): 8n parity tests; each draws L = 2B⌈log₂(2m_G)⌉ clauses uniformly, adds each violation bit w.p. ½; rejection prob p_w = ½(1−(1−w/m_G)^L). Few violations (u≤1): union bound over sets → escape ≤ 16^{−w}, total ≤ 1/15. Many violations (u>1): p_w>¼, union bound over assignments → ≤ 2^n(3/4)^{8n} < ¼. Success > 2/3; deterministic version (Ch05/06) replaces coins with expander codes + conditional-expectation selection.

**Evaluation trick for tests:** L_i(x) = Σ_{e∈S_i} v_e(x) (integer sum of violation bits); test passes iff L_i even. Beigel–Tarui polynomial p_ℓ: ≡1 (mod 2^ℓ) on even, 0 on odd, ℓ = n+1. Then Σ_x ∏_tests p_ℓ(L_i(x)) mod 2^ℓ = #passing. Product across tests truncated at ℓ−1 total copies of h(y)=y(y−1) (even at every integer ⇒ extra h-factors vanish mod 2^ℓ) → input degree ≤ k(m_test + 2(ℓ−1)) = O(n) — preserves the Taylor/interpolation step unchanged. One replacement form per *variable in a test* (tests read polylog many variables); branch on the O(n/√log n) most frequent variables first.

**Final assembly:** counter calls 2^{(log n)^{O_k(1)}} per leaf; σ ≈ (log log n)²/√log n keeps B polylog and total leaves ≤ 2^{O(ρ(n))}; leaves disjoint → sum = #G. Overall: **2^{O_k(ρ(n))} time, poly space, for general #k-SAT** (Theorem).
