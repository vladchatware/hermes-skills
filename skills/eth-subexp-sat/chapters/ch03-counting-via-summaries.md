# Ch03 — Counting via shared linear summaries

> Source: full_text.txt lines 1675–2102. The engine room: given a product of rational polynomial factors, compute Z = Σ_x ∏_f Φ_f by fixing measurements, then Taylor/interpolate.

## Setup

Target Z = Σ_{x∈{0,1}^n} ∏_{f∈F} Φ_f((x_v)_{v∈I_f}). Works over any commutative Q-algebra A (needed later: A_ℓ = Q[V]/(V^ℓ)). Give each incidence (f,v) its own indeterminate Y_{f,v}; suppose the product has degree ≤ d in the Y's. Replacement rows P⃗_{f,v}(T) of degree ≤ R with P⃗_{f,v}(0) = δ_v give

    H(T) = Σ_x ∏_f Φ_f((⟨P⃗_{f,v}(T), x⟩)_{v∈I_f}) ∈ A[T],
    H(0) = Z,   deg_T H ≤ d_H = dR.

## The design (Definition)

Data required, per evaluation point t ∈ [Q]:
- Partition [n] = S_{t,1} ⊔ … ⊔ S_{t,r}, |S_{t,g}| ≤ 2n/r (each group small).
- Assignment σ_f(t) ∈ [r] of each factor to a group.
- Integer measurement matrices C_{t,g} with ≤ c_{t,g} rows, **absolute row sum ≤ D**, Σ_g c_{t,g} ≤ 2τn. (Row-sum bound matters: rank alone doesn't limit measurement count — row (1,2,4,…,2^{n-1}) distinguishes all 2^n Boolean vectors.)
- Kernel condition: for g ≠ σ_f(t), C_{t,g}ξ = 0 ⟹ ⟨P⃗_{f,v}(t), ξ̃⟩ = 0. *Consequence:* with measurements fixed, each factor is a function of its own group's bits only.
- Coefficient hygiene: d_den = (R−1)!·Q! clears all denominators; integers have O(Q log Q + log D) bits.

## Separation lemma (the factorization step)

If A_g(x+ξ) = A_g(x) for all ξ ∈ ker C_h, h ≠ g (invariance across groups), then over any ring:

    Z_E = Σ_{y⃗ ∈ Y} ∏_{g=1}^r Σ_g(y⃗),   Y = ∏_g {−D,…,D}^{c_g}

— i.e. fix the measurement tuple (at most (2D+1)^c of them), factor the sum per group (each group enumerates ≤ 2^{|S_g|} bits), multiply. Cost: 2(2D+1)^c Σ_g 2^{|S_g|} Boolean vectors examined. This is Step 3+4 of the overview made rigorous.

## Taylor coefficients from fixed Boolean substitutions (the Möbius identity)

Q values H(1..Q) don't determine H. With q = ⌊d_H/Q⌋, J = q+1: it suffices to get H(t+z) mod z^J at each t (Hermite matrix for degree < QJ invertible over Q).

Problem: at t+z ≠ t the replacement rows no longer respect the design. Fix: write P⃗_{f,v}(t+z) = P⃗_{f,v}(t) + ΔP⃗_{f,v}(z) and introduce independent formal X⃗: inputs become ⟨P⃗_{f,v}(t), x⟩ + ⟨ΔP⃗_{f,v}(z), X⃗⟩. Since every X⃗-occurrence carries a z, the z^j-part has deg_{X⃗} ≤ j. Then recover Σ_x p_x(x) for any degree-q p_x via:

    Σ_x p_x(x) = Σ_{|E|≤q} Σ_{U⊆E} (−1)^{|E|−|U|} Σ_{x: x_i=1 ∀i∈E} p_x(1_U)

(Möbius inversion; monomial ∏_{i∈E} x_i selects assignments with x_i = 1 on E). All U ⊆ E pairs shared across j < J; compute in R = A[z]/(z^J) — one element tracks J Taylor coefficients.

## The three exponential costs (Common counting routine)

Total Boolean vectors examined per point: C_q · (2D+1)^{2τn} · 2^{2n/r}, where C_q = Σ_{s≤q} 2^s C(n,s) and

    log C_q ≤ q log(Q/R) + n log(1+2R/Q) = O(n·(R/Q)·log(2Q/R))   [η = R/Q bound]

So the whole exponent is

    2^{O(n[ (R/Q)log(2Q/R) + τ log(2D+1) + 1/r ])}

— exactly the overview's three costs: **interpolation** (Taylor data per point), **measurement enumeration**, **group enumeration**. With Ch04's parameter choice (b, w ≤ (log n)^β) the sum is O_β((log log n)²/√log n). Space: sequential enumeration, only current indices + accumulators + QJ coefficients.
