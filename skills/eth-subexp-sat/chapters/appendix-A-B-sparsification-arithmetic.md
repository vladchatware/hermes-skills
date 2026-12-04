# Appendices A & B — Sparsification; Exact arithmetic

> Source: full_text.txt lines 3721–4330.

## Appendix A — Partitioning the satisfying assignments (counting-preserving sparsification)

Normalized input: antichain of clauses (no tautologies/duplicates/subsets), all n declared variables kept, no unit propagation.

**Branching rule:** thresholds θ_j = M^j. Branch on shared literal set H (proper, nonempty, in a width-c clause) when deg_c(H) = #{width-c clauses ⊇ H} ≥ θ_{c−|H|}; priority smallest c, then largest |H|, ties deterministic. Children:
- F_A = G ∧ H (some literal of H true),
- F_B = G ∧ ⋀P_a ∧ ⋀_{ℓ∈H}{¬ℓ} (all of H false; each selected clause collapses to its petal P_a, z ≥ θ_j petals).

Children **partition** the parent's satisfying assignments (some-true vs all-false) — the disjointness that makes leaf counts add. All new clauses have width < c; old removed clauses each contained a new strict subset.

**Insertion accounting:** mark clauses on introduction; count every insertion incl. later deletions. Invariant: for i < j < k, fewer than 2θ_{j−i} marked width-j clauses containing a fixed i-set stay present (smallest-c priority bounds the old, largest-|H| priority bounds the new: #{a : S ⊆ P_a} = deg_c(H∪S) < θ_{c−|H∪S|} = θ_{j−i}). Deletions charged to the new subset that killed them ⟹ recurrence T_j ≤ 4nθ_{j−1} + 2Σ_{i<j}θ_{j−i}T_i ⟹ **T_j ≤ 4(3M)^{j−1}n**.

**Tree size:** depth ≤ Cn (C = 4Σ_{j<k−1}(3M)^j); B-child chosen ≤ Γn/M times (Γ = 2(3^{k−1}−1)); node described by depth + B-positions ⟹ ≤ (Cn+1)²·2^{(Γn/M)log₂(4CM)} nodes. Choose M a power of two with Γh ≤ σM (h = ⌈log₂(4CM)⌉): **M = O_k(σ^{−1}log(2/σ))**. Leaf occurrence bound B = 2Σ_{j<k}M^j ≤ 4M^{k−1} = O_k([σ^{−1}log(2/σ)]^{k−1}).

Per-node work poly_k(n, log M); parameter search poly_k(L_σ). This is the Counting Sparsification Lemma used in Ch06.

## Appendix B — Exact arithmetic and space (the bit-model closure)

Everything above counted ring operations; this appendix closes the gap to **bit operations** and bounds **space**. Punchline: every exponential-size sum is accumulated over ONE fixed denominator, so numerator bit-length grows only logarithmically in the number of summands.

- **p_ℓ coefficients:** e_j = a_j + b_jY with |a_j|, |b_j| ≤ 2^{O(ℓ²)}; successive monic division by h does O(ℓ²) eliminations, each tripling coefficient norms; poly(ℓ) bit ops/space.
- **Substituted inputs** θ_{f,v}(z;x) = ⟨P⃗_{f,v}(t), x⟩ + ⟨ΔP⃗, 1_U⟩: common denominator d_den = (R−1)!Q!, per-coefficient bound 2^{B_P}, B_P = O(Q log Q + log D).
- **Denominator chain:** monomials Δ = d_den^k; lifted factors Γ = Δ^{2ℓ−1} (from h^j, j ≤ ℓ−1); whole product Ω = Γ^{m_test}. Group sums: ≤ 2^{|S_g|} terms over one denominator; full contributions ≤ 2^n·B_1^{m_test}/Ω.
- **Accumulator T_t:** M_* ≤ 3^n(2D+1)^c signed updates — but updates ADD, they don't multiply ⟹ every intermediate ∥ΩT_t∥₁ ≤ M_*·2^n·B_1^{m_test}, per-coefficient bits O(log(M_*+1) + n + m_test·log B₁). "Exponentially many iterations contribute only log(M_*+1) to the bit estimate."
- **Hermite interpolation, fraction-free:** integer Hermite matrix V (entries C(u,j)t^{u−j}); answer per coordinate H_s(0) = N_H/(Ω·D_H) by Cramer + Bareiss fraction-free elimination (O(M_H³) integer ops, minors bound intermediates); exact division at the end (H_s(0) ∈ Z by construction); least residue mod 2^ℓ = the count.
- **Space:** sequential enumeration everywhere; store only construction + current indices + O(1) ring elements + QJℓ Taylor coefficients ⟹ poly bits.

## B.5 — Arithmetic for the technique overview

Same hygiene for the bounded-occurrence direct algorithm: polynomially many rational coefficients ⟹ polynomial-bit common denominator δ; clause products use ≤ 3n linear inputs ⟹ accumulate over δ^{3n}; Hermite interpolation poly-bit. Polynomial space, polynomial overhead.
