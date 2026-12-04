---
name: vonneumann-tgeb
description: "Knowledge base from 'Theory of Games and Economic Behavior' (von Neumann & Morgenstern, 1944; 3rd ed. 1953 with the 1947 axiomatic-utility appendix). Use for game-theoretic structure in trading: minimax gates, mixed strategies/randomized execution, coalition & side-payment analysis of market structure, simple-game power arithmetic, decomposition of portfolios, utility-scale invariance, standards-of-behavior regime reading. Trigger on: minimax, saddle point, characteristic function, imputation, bluffing, zero-sum vs non-zero-sum, fictitious player."
---

# Theory of Games and Economic Behavior — vN & Morgenstern (1944/1953)

**Source**: 3rd edition (1953, incl. "Second printing (second edition), 1947" lineage + the 1947 Appendix
*The Axiomatic Treatment of Utility*). Text from the archive.org Osmania scan OCR
(`~/Downloads/TGEB_djvu.txt`, 1.65M chars, ~310K words / ~410K tokens); user's Desktop PDF
(57 MB, 674 pp) is the same book **image-only** — no text layer. OCR quality strong through the
math core (characteristic function ×188, imputation ×387, saddle point ×33, Bluff ×49,
St. Petersburg ×3); known garbles: "minimax" mangled by m→rn artifacts (use "maximin"/main
theorem to search), "Barchetian" = "Bernoullian", Ch. XI heading OCR-duplicated as "66."
(sections run 56.x). The book itself uses "MAIN THEOREM"/minimax interchangeably.

## Structure (12 chapters + appendix → 10 study files in `chapters/`)
| File | Source | Core |
|---|---|---|
| ch01 | Ch. I (§1–4) | Economic problem; utility measurability; solutions = standards of behavior |
| ch02 | Ch. II (§5–11) | Moves, information sets as partitions, strategy, zero-sum scaffold |
| ch03 | Ch. III–IV (§12–17) | **Main (Minimax) Theorem**, saddle points, mixed strategies |
| ch04 | Ch. IV (§18–19) | Poker & bluffing; discrete→continuous method |
| ch05 | Ch. V (§20–24) | Three-person: coalitions, understandings, compensations |
| ch06 | Ch. VI–VIII (§25–39) | Characteristic function, imputations, domination; four-person parameters |
| ch07 | Ch. IX (§41–46) | Composition/decomposition; the transfer-arm coupling story |
| ch08 | Ch. X (§48–53) | Simple games: winning coalitions, monotonicity, weights ≠ power |
| ch09 | Ch. XI–XII (§56–65) | Non-zero-sum, fictitious player, negotiation; where Nash begins |
| ch10 | 1947 Appendix | Axiomatic utility proved; R-units as admissible scale |

References: `glossary.md` (17 terms) · `patterns.md` (10 trading patterns, source-cited) ·
`cheatsheet.md` (decision rules table + lineage).

## The eight core frameworks
1. **Minimax theorem**: every finite 2-person zero-sum game has a value + optimal mixed strategies
   — the proof that a guaranteed worst-case floor always exists in closed opposition.
2. **Mixed strategies as structural randomization**: predictability is the leak; bluff frequency
   is equilibrium, not sin (Waldegrave 1713, proved).
3. **Defensive vs offensive**: guaranteed strategies don't exploit mistakes — offense voids the
   guarantee. Floor and overlay are separable disciplines.
4. **Characteristic function + imputations**: coalitions as guaranteed-worth objects; outcomes as
   divisions; domination as (intransitive) enforcement ordering.
5. **Solutions = standards of behavior**: equilibria are stable *sets* (norms), not points —
   regime change is migration between solution sets.
6. **Essential vs inessential games**: is there cooperation surplus at all? Determines whether
   coalition math (and side payments like maker rebates) is the right lens.
7. **Decomposition**: composed games certify per-constituent — the license for per-market edge
   certs to transfer; coupling (drift) breaks the license.
8. **Axiomatic utility**: consistent mixture choice ⇒ numerical utility unique up to linear
   transform — expected-utility maximization is a theorem, R-units an admissible scale.

## Position in the trilogy (companion skills)
`bernoulli-ars-conjectandi` (1713: moral certainty, computable n, LLN) → `montmort-jeux-de-hazard`
(1713: avantage, problem of points, Waldegrave's mixed strategy) → **this book** (the proofs:
minimax, axiomatic utility, coalition theory) → Nash 1950+ (bargaining — explicitly *not* in
TGEB; don't mine here for it). Daniel Bernoulli's 1738 St. Petersburg "moral expectation" is
cited in TGEB §3 as the direct ancestor of numerical utility — the trilogy's hinge.

## Trading mapping (summary — patterns.md carries the full ten)
Maximin = the ≥0.05R/CI-excl-0 gate; structural execution noise = mixed strategy; overlays never
replace the floor; venue structure = coalitions + side payments; governance power = swing counts,
not stakes; port composition valid only while constituents stay decomposed (drift = coupling
alarm); cross-asset seams (OPEC→oil→BTC) = where decomposition fails = where transfer edge lives;
certify in R (scale-invariant by the appendix theorem).

## Usage
Ask for `vonneumann-tgeb` by name, or by topic (minimax gate / bluffing / coalitions /
decomposition / utility axioms), or a chapter file. All quotes verbatim from the 1953 OCR; when
quoting formally, prefer passages re-verified against the OCR (see session offsets: Ch.I @33261,
Ch.IV @496571, §25.1 @668692, §30.4 @756217, §56 @1305200, Appendix @1579253).
