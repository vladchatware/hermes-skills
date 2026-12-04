# Ch05 — Counting common zeros of sparse F₂ equations

> Source: full_text.txt lines 2906–3283. The counter Theorem (F₂-systems) — the interface the SAT reduction plugs into.

## Input/Output

System P: m_test ≤ cn equations over F₂, each a list of ≤ (log n)^c monomials, degree ≤ k (k, c fixed). Output: N(P) = #{x : all P_i(x) = 0} exactly, in 2^{O_{k,c}(ρ(n))} bit ops, poly space.

## One equation → integer factor

On Boolean inputs x^j ≡ x, duplicates cancel mod 2. Integer lift L_i(X⃗) = Σ_{M∈M_i} ∏_{v∈M} X_v (degree ≤ k, reads ≤ k(log n)^c vars). Then P_i(x)=0 ⟺ L_i(x) even.

Parity indicator mod 2^ℓ (ℓ = n+1 > log₂ of the answer): **p_ℓ(Y) = 1 − F_ℓ(Y)**, Beigel–Tarui modulus-amplifying polynomial complemented (Chan–Williams applied F_ℓ to violation sums; here we need the even-indicator):

    p_ℓ(Y) = (1−Y)^ℓ Σ_{j=0}^{ℓ−1} C(ℓ+j−1, j)Y^j = Σ_{j<ℓ} e_j(Y)·h(Y)^j,  h(Y)=Y(Y−1)

— p_ℓ ≡ 1 mod (1−Y)^ℓ and ≡ 0 mod Y^ℓ gives the {even→1, odd→0} mod 2^ℓ behavior; successive division by monic h yields the e_j (deg ≤ 1, integer coefficients; App B: |coeffs| ≤ 2^{O(ℓ²)}, poly(ℓ) construction).

## Keeping product degree linear (the V-truncation trick)

∏_i p_ℓ(L_i) has degree ~k·m_test·2ℓ — quadratic. Fix: each h-factor contributes a 2 at integer points, so any term with ≥ ℓ copies of h (across ALL equations) is 0 mod 2^ℓ. Track h-power in a formal V, coefficient ring **A_ℓ = Q[V]/(V^ℓ)**; factor B_i(V) = Σ_j e_j(L_i)h(L_i)^j V^j; multiply mod V^ℓ; sum coefficients with S_ℓ at the end (S_ℓ is linear only — applied after products). Consequences (Lemma):
- S_ℓ(∏B_i mod V^ℓ) ≡ ∏ 1_{even} (mod 2^ℓ);
- retained terms have Σ_i j_i ≤ ℓ−1 ⟹ input degree ≤ **d = k(m_test + 2(ℓ−1)) = O(n)** ✓ (ℓ−1 per factor budget, 2 from deg h; the ℓ=2 worked example shows which term dies).

So the Ch03 routine applies in A_ℓ: H(T) ∈ A_ℓ[T], deg_T H ≤ d_H = kR(m_test+2(ℓ−1)), S_ℓ(H(0)) ≡ N(P) mod 2^ℓ, exact by least residue. Interpolation stays over Q; the congruence is only used at Boolean T=0.

## Cost with a supplied design

Same three-cost bound; denominators telescope: monomials over d_den^k, factors over Γ = Δ^{2ℓ−1}, product over Ω = Γ^{m_test} — one fixed denominator for exponentially many summands (the App B lever). Bit lengths poly throughout.

## High-incidence branching + proof assembly

One variable may sit in many scopes. Split: λ = ⌈log₂n⌉, b₀ = ⌈M/n⌉·⌈√λ⌉; branch on S = {v : v in > b₀ scopes} — |S| ≤ M/b₀ ≤ n/√λ branches of 2^{|S|} ≤ 2^{n/√λ}, each with max incidence ≤ b₀ and n′ ≥ n/2 free vars. Per branch: substitute fixed bits over F₂ (degree, sparsity preserved), relabel, choose Ch04 parameters with β from b, w ≤ (λ′)^β. Resulting costs: r = Θ(√λ′/ν′²), Q = Θ(λ′/ν′), R = O_{k,c}(√λ′), D ≤ (2n′)^{1/128}; exponent O_{k,c}(n′ν′²/√λ′) = O_{k,c}(ρ(n)); branch overhead 2^{n/√λ} absorbed. Total: Theorem. Guards (2(b+w)D² ≤ M′, 2Qr² ≤ n′, R ≥ 32, 6R ≤ Q, binomial tail) checked in exact integer arithmetic; on failure fall back to 2^n enumeration — only finitely many n, absorbed.
