# Ch04 — Constructing low-degree replacement forms

> Source: full_text.txt lines 2103–2905. Builds the design of Ch03 from bare factor scopes: rows P⃗_u of degree R−1 ≪ Q, measurement matrix C^B with few rows, balanced group assignments. This is where the (−1)^j interpolation on permutation matrices earns its keep.

## Setting

Factor scopes I_f ⊆ [n], |I_f| ≤ w, each variable in ≤ b factors, M = Σ|I_f| ∈ [n, bn]. Parameters: r ≥ 2 groups, 1 ≤ R < Q, 0 < τ ≤ 1/2, D = r^{2Q}.

## Auxiliary coordinates B

Label space B = ([r]^Q)², |B| = D = r^{2Q}: a label u = (a_u, d_u) is a pair of group-sequences. Seek rows P⃗_u(T) ∈ Q[T]^{1×B}, deg ≤ R−1, P⃗_u(0) = δ_u, such that ⟨P⃗_u(t), ζ⟩ is determined by ζ|_{S_{t,d_u(t)}} and C^Bζ. The point t=0 restores the identity; the t>0 values are "read through" measurements.

## M₀ via commuting swaps + interval interpolation

- ϑ_s swaps entries s of (a_u, d_u); Π_s its permutation matrix. They commute, Π_s² = I; V₀ = ∏_s Π_s exchanges the whole sequences (support condition with ZERO mismatches).
- W₀ = ½Σ_s(I−Π_s). On the common eigenbasis, W₀ψ = jψ, V₀ψ = (−1)^jψ.
- **Key move:** interpolate (−1)^j on an interval I = {A₀,…,A₀+R−1}: f_I(z) = (−1)^{A₀}Σ_{j<R}(−2)^j C(z−A₀, j), deg ≤ R−1. Set **M₀ = V₀·f_I(W₀)**.
- Eigenbasis is explicit: ψ(u) = ∏_s ψ_s(a_u(s), d_u(s)) from ±1-eigenvectors of the r×r swap; j = #positions with eigenvalue −1 ~ Bin(Q, (r−1)/2r).
- **C^B** := transposes of basis vectors with j ∉ I. Then ker C^B ⊆ fix(M₀), and #rows = D·Pr[W ∉ I] ≤ εD by Hoeffding (tail).
- Support: deg f_I ≤ R−1 ⟹ every nonzero M₀[u,y] has |{s : a_y(s) ≠ d_u(s)}| ≤ R−1.

## Rows

For each nonzero M₀[u,y]: E_{u,y} = {s : a_y(s) ≠ d_u(s)}, kill it with φ_{u,y}(T) = ∏_{s∈E}(1−T/s) (deg ≤ R−1, φ(0)=1). Then

    P⃗_u(T) = δ_u(I−M₀) + Σ_y M₀[u,y]·φ_{u,y}(T)·δ_y.

Kernel implication and measurement-determinacy follow from ker C^B ⊆ fix(M₀) + support bound. Coefficients: d_den = (R−1)!Q! makes everything integral, row coefficient-sum ≤ 2^{O(Q log Q)}. (Worked Q=R=2 example in paper: 4-coordinate toy showing c(ζ) = ζ₀−ζ₁−ζ₂+ζ₁₂ as the one shared measurement.)

## Grouping variables and factors (conditional expectations, deterministic)

Choose a_v, d_f ∈ [r]^Q (variable's group sequence; factor's group sequence) with u_{f,v} = (a_v, d_f):
- max label load ≤ 2M/D, and per (t,g): #{v : a_v(t)=g} ≤ 2n/r.
- Method: potential Φ + Ξ (label collisions + group imbalance); EΦ ≤ M(b+w), EΞ ≤ Qn; conditionally fix one sequence at a time (method of conditional expectations — deterministic, poly(n,M,F,D,Q,r,b,w) bit ops). Hypotheses: 2(b+w)D² ≤ M, 2Qr² ≤ n.

## Placing copies

h = max label load; h copies of B. Place (f,v) at position (c(f,v), u_{f,v}); ι embeds x ∈ Q^n into copies (same x_v in all its positions), π_c projects. Rows P⃗_{f,v} = P⃗_{u_{f,v}}·π_{c(f,v)}·ι; measurements C_{t,g} = restricted Ĉ = diag(C^B,…,C^B)·ι. Row sums stay ≤ D (ι merges columns, can't increase Σ|entries|); Σ_g c_{t,g} ≤ rh·εD ≤ 2τn with **ε = τ/(rb)**. Kernel condition transfers per copy. This is the "same variable in several auxiliary positions" bookkeeping.

## Parameter choice (Lemma — the tuning)

For b, w ≤ λ^β (λ = ⌈log₂n⌉, ν = ⌈log₂λ⌉), large n:

    r = ⌊√λ/ν²⌋,  Q = ⌊λ/(128ν)⌋,  R = (β+3)⌈√λ⌉,
    τ = 1/(rλ),  ε = 1/(br²λ),  D = r^{2Q} ≤ 2^{λ/128}.

Interval I centered at μ = Q(r−1)/2r; Hoeffding: Pr[W∉I] ≤ 2e^{−R²/8Q} ≤ λ^{−(β+2)} ≤ 1/(br²λ) ✓. Balance inequalities ✓. And

    (R/Q)log(2Q/R) + τ·log(2D+1) + 1/r = O_β(ν²/√λ)

— the three costs simultaneously O((log log n)²/√log n). All parameters computable + checkable in poly_β(log n); finitely many small n fail (fallback: brute force, absorbed in constants).
