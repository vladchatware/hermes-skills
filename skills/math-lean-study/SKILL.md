---
name: math-lean-study
description: Study/verify openai/math repo preprints and Lean proofs.
---

# Studying openai/math preprints + Lean proofs

Repo: `~/Projects/math` (clone of github.com/openai/math, 3.6G, depth-1; resync with `git clone --depth 1` — full/blobless clones 400/timeout on this connection).

## Layout
- `preprints/<Slug-Date>/paper.pdf` + `build/*.tex` (grep the **tex**, not the PDF).
- `lean/ComparatorChallenges/<Area>.lean` = sorry'd **challenge statements** (sorry there is correct, by design); sibling `.json` = comparator spec → names the `solution_module` + permitted axioms.
- `lean/OAI/...` = solution modules (the actual machine-checked proofs).
- `history.md` = READ FIRST per claim: withdrawals, sign-error retractions, revisions.
- `reasoning_traces/` = model-output samples for a few papers.

## Static audit (cheap, do before any compile)
In the solution module dir:
`grep -rc "sorry" <dir> --include="*.lean" | grep -v ":0$"` → must be empty.
`grep -rn "^axiom \|unsafe \|native_decide" <dir>` → must be empty.
Check the challenge JSON's `permitted_axioms` = only propext/Quot.sound/Classical.choice.
Caveat: zero-sorries ≠ kernel-checked. Compile is the only proof.

## Compile verification — NOT viable on this Mac (2026-11-24, measured)

the operator halted a ClassSeparation compile at ~1h05m: 4 parallel lean processes, memory pressure, disk
went 90%→94% (~12GB consumed by build + toolchain). Repo is now 440K lines of VPVNP Lean on an
x86_64 4-core Mac with ~44GB free — a full dependent-module build would take hours and tens of GB.
**Decision: static audit only on this machine.** If kernel-check is ever needed, run it on a Linux
box or a beefy VM, not here. elan/lake installed then fully removed (`~/.elan` deleted,
`.lake/packages` + `.lake/build` deleted); re-install costs ~5 min if ever needed.

The historical recipe (kept for a capable machine):
1. `curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y` (installs pinned toolchain from `lean/lean-toolchain`).
2. `cd ~/Projects/math/lean && ~/.elan/bin/lake exe cache get` — mandatory; never build mathlib locally (~10GB+).
3. Build ONE module only: `lake build OAI.Computability.VPVNP.ClassSeparation` (never bare `lake build`).
4. Verdict: `lake env comparator ComparatorChallenges/<Area>.json` — exit 0 = theorems proved within permitted axioms.

## Study doctrine (the operator's direction)
- Math FIRST, Lean second: read `build/main_full_version.tex` for the argument; use Lean only to check what is *certified* vs *claimed* (paper may prove more than the Lean theorem states — e.g. sharper exponents).
- Never burn context reading hundreds of solution files: read the challenge `.lean` (exact statement), the solution's `Main.lean` (assembly), spot-check one bound module.
- HN/community misreads to preempt: subexp ≠ poly (no P=NP); reductions blow up n so NP-hardness stands; SETH-based conditional lower bounds dying ≠ faster algorithms exist.

## Pinned references (snapshot @ clone SHA 7ef5c0cc, 2026-10-28)
- `references/eth-paper-2026-10-25.pdf` — the ETH paper exactly as studied (repo PDFs can change/withdraw; trust this copy).
- The reference audit pack: `challenge-SubexponentialSAT` (Lean + JSON) and `solution-Main.lean` + `solution-SubexpMainTheorem.lean` — the full audit pattern as a worked example: sorry'd challenge → comparator spec (permitted axioms) → sorry-free solution assembly.

## Findings log
- 2026-10-28 ETH paper (Oct 25 2026): claim = deterministic exact #k-SAT counter, poly space, 2^(n/(log n)^0.5+o(1)). Lean certifies the weaker `n(log log n)^2/sqrt(log n)` exponent (rational interpolation); the paper's sharper tensor-contraction bound (App. D) is NOT in the Lean theorem. Solution tree static-clean; compile receipt still owed. Shepherds: Impagliazzo/Paturi/Williams, no verdict yet. Repo QA history: 3 withdrawals Oct 7 (sign error).
- 2026-11-25 second repo in scope: **1337isnot1337/solved-conjectures** (Cinna Davis + "GPT-6.2 Astra", AI-driven). ~150 named conjecture resolutions (combinatorics/number theory), each with proof + Lean 4 formalization + Python verifier + axiom audit + replay receipt + GitHub Actions CI. Lean legend: ✅ full, 🟢 partial+CAP, 🟡 partial, ⬜ none. Unrefereed by design, no priority claims, external contributions credited (tomdif). Highlights: lonely-runner classifications for 5–14 speeds (🟢), Erdős #607 (✅), Steinke–Zakynthinou agnostic VC (✅ counterexample direction), Nuttall cumulants (✅), CFH disproof sits at importance rank 12. Epistemics: strongest machine-checking culture seen at this scale; residual risk = statement-fidelity (formalized theorem ≠ intended conjecture), same class as openai/math. Trust gradient follows the Lean status column.
- 2026-12-03 second standing repo in scope: **anthropics/formal-math** (`~/Projects/formal-math`, 124M, cloned depth-1 @ 6bb031d). Six projects: zeta23 (>2/3 of zeta zeros simple+on-line, Alpöge–Furman arXiv:2608.13637, AUDIT.md, Palomar-submitted), 3sum-apsp (Alman–VW, 3SUM n^1.9992/APSP n^2.99942), eth (2^O(k²n·loglog n/√log n) #k-SAT counter, refutes ETH), vp-vnp (m^(c·(log m)^(1/3)) lower bounds ⇒ VP≠VNP), lattices (4 quantum structured-lattice papers = NSA Dec-1 advisory kernel, NOT Palomar-submitted, manual CI only, 4328 files), isp-hilbert-spaces (Dec 2: ISP negative answer on ℓ², ONLY 16 Lean files + DEVIATIONS.md + comparator; freshest claim in the repo, Hexagon "to appear"). Static audit: all 7 zeta23 hits = doc-comment artifacts (axiom pair inside tactic docstring); lattices `unsafe` hits = declared-untrusted meta layer (word-RAM machine model); eth/3sum-apsp/vp-vnp/isp clean. Statement files short & faithful by eye (isp Statement.lean checked). Notes: eth + vp-vnp results ALSO exist in openai/math (cross-lab duplication — parallel AI-lab race or shared provenance, unresolved); vp-vnp README row added Nov 27 by external PR #54 which dropped the "no human mathematician has checked" disclaimer same day; no independent review group for ISP yet. Compile ban applies (skill rule).
- 2026-11-24 release (9 papers, 2 families; repo HEAD 3344da599): **ω = 9/4 exactly over every field** (matrix multiplication) with matching formal-circuit lower bound + closed rectangular formula `ω(a,b,c)=x+y+((x+y)z−xy)₊²/4xyz`, dual exponent α=1/2; framework = "Euclidean geometry in the asymptotic spectrum of tensors" (completes Strassen's spectrum program). Also: **strongly polynomial LP (Smale's 9th)**, **polynomial Hirsch disproved**, **fixed-petal sunflower conjecture**, exp(log²N/loglog²N) lower bounds for Hamiltonian-cycle poly + permanent. The Nov-23 VP≠VNP paper (440K-line VPVNP Lean, studied 2026-11-24 morning) is **subsumed by the new hierarchy papers within one day**; original left unchanged. Formalization: `lean/OAI/LinearAlgebra/SpectralBooks` (498 files, 687,761 lines), comparator `MatrixExponent` (square_exponent, dual_exponent, rectangular_exponent), static audit clean (no sorry/axiom/unsafe/native_decide), NOT kernel-checked (see compile note above). No independent review group named in history.md for this batch.
