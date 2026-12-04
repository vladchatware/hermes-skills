# Ch06 — Reducing #k-SAT to counting common zeros

> Source: full_text.txt lines 3284–3720. From sparse k-CNF to O(n) parity tests, deterministically; then the full pipeline.

## Parity tests over violation bits

v_e(x) = clause-e's violation bit over F₂ (product of (1+x_v)/x_v per literal; tautology → 0, empty clause → 1; deg ≤ k, ≤ 2^k monomials). A binary matrix A (m columns) defines P_A: row i tests Σ_{e:A_ie=1} v_e(x) = 0. Satisfying assignments pass every row; N(A) = #F + D(A) where D(A) = nonsatisfying survivors. **Key monotonicity:** #F is the same for every candidate row, so the row minimizing N also minimizes D — the algorithm never needs to know #F to do greedy selection.

Rows stored as lists (e, c) ∈ [m]×{0,1}; list length s reads ≤ ks variables, expands to ≤ 2^k·s monomials (eq:hash-query).

## Stage 1 — Tanner-code tests (reject small violation sets)

Lemma: deterministic A⁽⁰⁾ with ≤ 3n rows, each of weight ≤ D₀ = 320000·B²μ³ (μ = ⌊log₂m⌋+1, P = 20000·B²μ²), s.t. any nonzero accepted violation vector has support ≥ m/P. Construction:
- Bipartite Cayley-like graph on two copies of {0,1}^{ℓ_G}: left vertex u, port j → u ⊕ s_j; d_G = min(m, D₀) ports, q_G·d_G ∈ [m, 2m).
- Shifts (s_j): ε-biased with ε = 1/(200Bμ) (eq:hash-walsh) — random works (Hoeffding + union: 2q_G e^{−4μ} < 1), found by exhaustive search. Walsh characters diagonalize the adjacency: eigenvalues d_G (const) and ≤ εd_G (rest) ⟹ mixing bound e_G(U,V) ≤ d_G|U||V|/q_G + εd_G√|U||V|.
- Local code A_loc: c_G = ⌈d_G/8B⌉ random rows, local distance δ = 1/(100Bμ) by counting + union bound; exhaustive search finds it.
- Edge-based Tanner code: bits on edges, A_loc constraints at every vertex. Nonzero codeword: every touched vertex sees ≥ δd_G nonzero edges ⟹ h′ ≥ δd_G·max(|U|,|V|) and h′ ≤ e_G(U,V); combining: √|U||V| ≥ (δ−ε)q_G ⟹ **h′ ≥ m/P**.
- Shorten to any m edge coordinates. Row count: 2q_Gc_G ≤ 3n (case q_G=1 and q_G>1 both).

## Stage 2 — Greedy rows via conditional expectations (counting-driven)

Lemma: append 3n rows of list length P; result N(A) = #F; uses ≤ 3n(2m)^P common-zero counts; final system ≤ 6n rows, ≤ 2^k·max(D₀,P) monomials each.
- After A⁽⁰⁾, every survivor has |supp v(x)| ≥ m/P. A uniform length-P list misses the support w.p. ≤ (1−1/P)^P < e^{−1}; one hitting coefficient makes the parity uniform ⟹ ≥ ¼ of candidates reject each survivor ⟹ E D(A;h_γ) ≤ ¾D(A).
- Greedy: evaluate N(A;h_γ) for all (2m)^P candidates (via Ch05!), append a minimizer. After 3n rounds: ≤ (¾)^{3n}·2^n = (27/32)^n < 1 ⟹ zero. Deterministic; never needs #F.

## Counting one sparse formula + the general case

Sparse formula (m ≤ Bn, B = (log n)^{O_k(1)}): A⁽⁰⁾ construction exp((log n)^{O_k(1)}); ≤ exp((log n)^{O_k(1)}) counter calls, each 2^{O_k(ρ(n))} — total (n+m)^{O_k(1)}·2^{O_k(ρ(n))}, poly space (candidates examined sequentially).

General formula: disjoint sparsification (App A lemma) with σ = 1/s, s = ⌊√λ_n/ν_n²⌋: tree ≤ 2^{n/s}·poly_k(n,s) nodes, leaf occurrence bound B = O_k((s·log s)^{k−1}) = (log n)^{O_k(1)}. n/s = O(ρ(n)) — both leaf count and per-leaf exponent are 2^{O_k(ρ(n))}. Sum leaf counts (disjoint). DFS traversal, n+1-bit accumulator. **Main Theorem.** Edge cases: n < 20 exhaustive; empty clause → 0; no clauses → 2^n; s < 2 (finitely many n) exhaustive.
