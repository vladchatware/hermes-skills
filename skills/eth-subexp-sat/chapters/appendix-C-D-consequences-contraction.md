# Appendices C & D — Consequences; the sharper n/√log n bound

> Source: full_text.txt lines 4331–6009. Appendix E is bundled in D (proof of the contraction theorem).

## Appendix C — Additional consequences of refuting ETH

**Circuit lower bounds.** E^NP ⊄ SIZE(O(n)) (qualitative, Williams' implication ETH-false ⟹ E^NP no linear circuits, applied to the new algorithm); quantitative: a language in E^NP needing circuits > c·n·√log n infinitely often. Proof sketch: Žák hierarchy gives H ∈ NTIME(2^n)\NTIME(2^{n/2}); JMV locality-r=2 reduction makes φ_n satisfiable iff 1^n ∈ H with an O(n)-gate decoder; W = lex-first satisfying assignment bit-function is in E^NP (NP oracle finds it); if W had s_n ≈ ηn√log n circuits, H would sit in NTIME(2^{n/2}) — contradiction via the n/√log n SAT bound on the test circuit (U_n ≈ 3ηn√log₂n variables, ≤ 5U_n clauses). Note: no NP circuit lower bound claimed.

**Inverting constant-output-locality maps.** G with G(x)_i = g_i(x|_{S_i}), |S_i| ≤ d: exact preimage count + preimage search in 2^{O_d(ρ(n))}, poly space. CNF has width ≤ d, ≤ 2^d·m clauses, NO auxiliary variables; self-reduction for search; uniform sampling also possible. Corollary: constant-locality Goldreich candidates have 2^{o(n)} inversion (poly-time one-wayness untouched).

## Appendix D — A sharper bound via Boolean tensor contraction

**Networks:** bipartite multigraph, one bit per edge, tensor T_v : {0,1}^{δ(v)} → ring per vertex; contraction Z = Σ_x ∏_v T_v. Size = #edges.

**Contraction Theorem.** s = size, max degree ≤ ⌈s^{9/10}⌉, vertices poly-bounded, entries in B_{P₀,ℓ} = (Z/2^{P₀})[V]/(V^ℓ), 1 ≤ P₀,ℓ ≤ Cs, each entry computable in (s+L)^b·2^{As^{9/10}} time ⟹ contraction computable in (s+L)^{O(1)}·2^{O(s/√log s)} bit ops, poly space. (ℓ=1 allowed!)

**Algorithm idea (App E):** replace one global Taylor expansion by RECURSION on wires. Per call: Cauchy-type deformation W_{xy}(T) = C(T)/(C′(0)(T−(y−x))) on a grid S = {−L..L−1} (complete residue system mod 2^{a+1}, L = 2^a); packet packing of edges into L-slot bundles with balanced vertex labelings ([r]^a labels, r=64, conditional expectations); two-adic structure of the grid gives entrywise integrality of W(t+αz) (v₂ bookkeeping); **tapered Hermite recovery**: node t of valuation i = v₂(t) needs only q_t = h·max(0, u−i) Taylor coefficients at precision p_t = p + 8hD_t + 8M(a+1) — valuation near 0 buys precision, valuation near a buys cheapness; mode monomials of weight j carry 2^j, so only total weight < precision survive: 2^{O(M/√u)} modes, each factoring into contractions of ≤ M/8 wires. Depth d: M = O(s·8^{−d}), u = Θ(λ/2^d) ⟹ exponents sum geometrically to O(s/√log s). Coefficient ring O = Z₍₂₎[U]/(f), f monic deg 4λ irreducible mod 2 (F_{2^e} points with unit differences for interpolation); canonical entrywise lifts; all valuations coordinatewise.

**Fixed density (m ≤ Dn):** clause-vertex network, one port per distinct variable, equality-tensor trees to unify copies; s = n + m = O_{k,D}(n) wires ⟹ **2^{O_{k,D}(n/√log n)}** — the sharp bound; ℓ = 1 here (pure mod 2^{n+1} arithmetic, no V needed).

**Arbitrary density:** sparsification + parity-test pipeline as in Ch06, but the product of lifted test factors is re-encoded on **incidences** (z_{iv} indeterminates): multilinearize; incidence degree of retained monomials ≤ K = k(a + 2(ℓ−1)) = O(n). Index monomials by group-pair subsets: J = ⌈n^{1/4}⌉ test-groups × variable-groups; per pair ⌈log₂C(N_gh, d_gh)⌉ wires; arrays (d_gh) ≤ 2^{O(√n log n)}; wire budget M ≤ J² + K·log(e(N+K)/K) = O_{k,c}(n·loglog n). Tensor entries: test side by subset-sum inversion (Möbius over 2^{|S_i|} subsets — 2^{λ^{O}} per group); variable side: entry = 2^{#{v : b_v = 0}} mod 2^p. Contraction theorem with s = nν ⟹ **2^{O_{k,c}(n·loglog n/√log n)}**. Branch overhead (high-incidence fixing + arrays) 2^{n/√λ + O(√n log n)} — absorbed.

**Single algorithm, both bounds:** clause network if m ≤ n·ν (covers all fixed D for large n), parity queries otherwise.
