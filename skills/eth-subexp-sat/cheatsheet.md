# Cheatsheet — eth-subexp-sat

## The theorem (memory handle)
```
#k-SAT exact count, k fixed:
  time   (n+m)^{O_k(1)} · 2^{O_k( n·(loglog n)²/√log n )}   [general m]
       (n+m)^{O_k(1)} · 2^{O_{k,D}( n/√log n )}             [m ≤ Dn; App D, not Lean-checked]
  space  (n+m)^{O_k(1)} bits
  model  deterministic Turing, bit operations (App B closes arith→bit gap)
```
ρ(n) = n(loglog n)²/√log n = n/(log n)^{1/2+o(1)} → 2^{o(n)} → ETH, SETH, Gap-ETH, NSETH, #ETH all FALSE (deterministically; randomized variants too).

## What it does NOT say
- NOT P=NP (still superpolynomial).
- No subexp for general NP problems (reduction blowups kill 2^{o(n)}).
- No unconditional speedups for edit-distance/LCS/etc. — OVC & friends still standing.
- n/√log n version needs tensor contraction (App D), not in the Lean theorem.

## Pipeline (one screen)
```
general #k-CNF
  → [App A] sparsify disjointly: ≤ poly·2^{σn} leaves, B occ/variable   (σ ≈ (loglog n)²/√log n)
  → [Ch06] leaf → O(n) sparse F₂ equations (parity tests, expander codes + cond. expectation)
       common zeros = satisfying assignments
  → [Ch05] F₂-equation counter: exact common-zero count in 2^{O(ρ(n))}
       [Ch03] fix r = rank(I−M₀) shared measurements y = Mx  → sum factors per group
       [Ch04] replacement forms: degree-R linear forms in lifted X⃗, deg_T H = O(nR)
       evaluate H at Q points × R₀ Taylor coeffs (truncated rings, Z/2^ℓ[z]/z^d)
       [Ch03] Hermite-interpolate → H(0) = count
  → sum leaf counts (disjoint) = #F
```

## Key knobs
| knob | meaning | tuned to |
|---|---|---|
| σ | sparsification blowup per leaf | (loglog n)²/√log n |
| B | occurrences/variable at leaf | (σ^{-1}log(2/σ))^{k−1} = polylog |
| R | replacement degree | ~(log n)^{1/4}·(loglog n) |
| Q | evaluation points | > nR/R₀ |
| r | measurements = rank(I−M₀) | small via (−1)^j interval interpolation |

## Evidence status (2026-10-28)
- Lean: challenge `ComparatorChallenges/SubexponentialSAT.lean` (sorry'd statement) + solution `OAI/Algorithms/SubexponentialSAT/` (~900 files, zero sorry/axiom/unsafe, permits only propext/Quot.sound/Classical.choice). Certifies ρ(n) version, tape-level TM, single fixed machine. **No public compile receipt yet.**
- Shepherds: Impagliazzo, Paturi, Williams — requested early release; no verdict yet.
- Repo context: ~750 preprints/5wk; 3 withdrawn Oct 7 (sign error). Independent scrutiny = compile + expert read.

## Receipts to watch
1. First independent `comparator` run / lake build of the solution module (mathlib-pinned).
2. Shepherd-group statement.
3. Attack on App B bit-model or App D contraction constants — likeliest spots for a revision.

## One-line answers
- "Is NP easy now?" — No: 2^{n/(log n)^{1/2+o(1)}} is still exponential; reductions destroy the gain.
- "Are SETH lower bounds dead?" — As *conditional theorems* yes; surviving unconditional bounds come from OVC/unbounded-width SAT, both untouched.
- "Is it proven?" — Machine-checkable proof exists and audits clean statically; nobody has compiled it publicly yet. True-until-compile-fails, not proven-until-compiled.
