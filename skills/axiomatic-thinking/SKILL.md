---
name: axiomatic-thinking
description: "Knowledge base from 'Axiomatic Thinking I & II' (Ferreira, Kahle, Sommaruga eds., Springer 2022 — Hilbert's 1917 Axiomatisches Denken centenary corpus, 22 papers). Use for framework discipline in trading: axiom sets before signals, implicit definition, calibration-not-consecration (proof-theoretic ordinals ↔ WAIT gate), reverse-mathematics edge attribution, intensional strategy audit, Weil/Petitot framework-first transfer strategy, principled forgetting, backtest postulates (Church-Turing hygiene), regime-level logic refutations (Bell), declared residue for discretion. Trigger on: axioms, assumptions audit, framework-first, calibration, attribution, postulates."
---

# Axiomatic Thinking I & II — Hilbert corpus (Springer 2022)

**Source**: user's PDFs `~/Downloads/thinking 1.pdf` (209 pp) + `thinking 2.pdf` (266 pp), Springer
*Axiomatic Thinking I/II* — centenary volumes for Hilbert's 1917 Zurich talk *Axiomatisches
Denken*. PDFs have broken xref streams (pypdf fails 100%); extracted via pymupdf →
`/tmp/axiomatic_thinking_full.txt` (1,231,238 chars, 199,702 words / ~266K tokens). Text quality
good; ligature quirks: "ﬁ/ﬂ" pairs split in search ("de nition"), OCR-dropped title pages on two
Vol II chapters (boundaries recovered via running heads + References blocks).

## The 22 papers (slices `v1c*`/`v2c*` in the book-to-skill workdir of 2026-10-28)
**Vol I**: Hilbert's 1917 talk (DE+EN) · Kahle–Sommaruga study · Bernays (Scope and Limits) ·
Agazzi (Semantic Function) · Engeler (Aristotle in combinatory logic) · Ferreirós (Dedekind/Peano
vs Hilbert/Bourbaki) · Mazur (Seminar Notes) · Schroeder-Heister (Identity of Proofs) · Sieg
(Proofs as Objects) · Smoryński (Where Do Axioms Come From?) · Panel (Koellner/Rathjen/van Atten).
**Vol II**: Halbeisen (Metamathematics framework) · Jäger (Cut elimination, KP) · Pohlers
(Performance of Axiom Systems — ordinal calibration) · Rathjen (Well-ordering, reverse math) ·
Bell (Axiomatic continuity, refutes LEM) · McLarty (Abstract generality/forgetting) · Pambuccian
(Varieties of infiniteness) · Petitot (Axiomatics for RH, Weil strategy) · Boker–Dershowitz
(Church-Turing thesis) · Giulini (Physics) · Weingartner (Religion).

## Skill structure (5 thematic chapters in `chapters/`)
| File | Covers |
|---|---|
| ch01 | Hilbert's talk + study + Bernays: Fachwerk, universality, scope limits |
| ch02 | Agazzi + Smoryński + Ferreirós + Bell: semantics, origins, two lineages, axiom-refutes-logic |
| ch03 | Proof theory: identity of proofs, proofs as objects, metamathematics, ordinal calibration, reverse math |
| ch04 | Reasoning at work: Mazur, Pambuccian, Petitot/Weil, Church-Turing, the Panel |
| ch05 | The method exported: McLarty (forgetting), Engeler, Giulini, Weingartner |

References: `glossary.md` (17 terms) · `patterns.md` (11 trading patterns, source-cited) ·
`cheatsheet.md` (12 decision rules + lineage).

## The eight core disciplines
1. **Fachwerk first** — axioms (fill/latency/regime assumptions) stated before theorems (signals).
2. **Implicit definition** — primitives mean what the axioms make them mean; no axioms = noise.
3. **Calibration not consecration** — Gödel bars absolute proof; assign gauges (n, CI, coverage).
   The ≥0.05R gate is an ordinal assignment, "underpowered ≠ dead → WAIT" is its output.
4. **Reverse-mathematics attribution** — prune assumptions until the edge breaks; survivors are
   load-bearing; that set is what a drift regime invalidates.
5. **Intensional audit** — same-PnL systems differ in derivation path; fragility lives in the path.
6. **Framework-first (Weil/Petitot)** — build the structure in which hard edges appear naturally;
   the transfer-arms doctrine, mathematically certified.
7. **Principled forgetting (Grothendieck/McLarty)** — abstraction that composes over local detail;
   ornament test (Giulini): must generate or forbid trades.
8. **Postulate hygiene (Boker–Dershowitz)** — backtests prove relative to fill/latency/queue
   postulates; ship them. Regime-level logic breaks (Bell) get rebuilt logics, not patched params.

## Position
Fourth pillar: `bernoulli-ars-conjectandi` (what to conclude under uncertainty) ·
`montmort-jeux-de-hazard` (edge structures) · `vonneumann-tgeb` (game proofs) · **this corpus**
(what you may assume; how proofs relate to assumptions). Companion: Daniel Bernoulli's moral
expectation enters TGEB §3; Hilbert's axiomatics enters wherever a gate is pre-registered.

## Usage
Ask for `axiomatic-thinking` by name, topic (attribution / calibration / forgetting /
postulates), or chapter. Quotes verified against the pymupdf extraction; key offsets: Hilbert
talk @12778, Pohlers @641013, Bell seam @850600, Boker opener @952940, Giulini @1057983.
