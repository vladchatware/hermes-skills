# Ch.3 — Proof Theory: Proofs as Objects, Systems as Instruments

## Schroeder-Heister, "Axiomatic Thinking, Identity of Proofs, and the Quest for an Intensional Proof-Theoretic Semantics"
Starting from Hilbert's talk: classical semantics is *extensional* (truth values). Proof-theoretic
semantics wants the **identity of proofs** to matter — two derivations of the same theorem can be
different objects with different content. Intensional semantics: the *way* a result is obtained is
part of its meaning.

## Sieg, "Proofs as Objects"
Program statement: "the objects of proof theory shall be the proofs carried out in mathematics
proper." Rigor lies in systematic organization; proofs must be reified — made into manipulable
objects — before they can be transformed, compared, and bounded. (Sieg's historical work on
Gödel/Gandy runs through the volume's background.)

## Halbeisen, "A Framework for Metamathematics"
Hilbert's program revisited via three registers: **actual mathematics** (practice), **formal
mathematics** (its formal shadow), **metamathematics** (the study of the shadow). Proposes a
framework for relating them — the metatheory's job is to say what the formal machinery achieves
*for* the practice.

## Jäger, "Simplified Cut Elimination for Kripke-Platek Set Theory"
Technical core: cut elimination — the procedure that removes detours from proofs — simplified for
KP set theory. Normalization as the engine of structural insight into proofs.

## Pohlers, "On the Performance of Axiom Systems"
The calibration doctrine: "one of the aims of proof theory is to calibrate the strength of axiom
systems by invariants" (ordinal analysis). Given Gödel's limits, absolute consistency is out; but
**relative strength is measurable** — assign each system its proof-theoretic ordinal and rank the
zoo. An axiomatic system is an *instrument*, and instruments have gauges.

## Rathjen, "Well-Ordering Principles in Proof Theory and Reverse Mathematics"
Reverse mathematics: to prove a theorem T is to find the *weakest axiom system that still proves
it* — theorems are equivalent to the axioms they need. Well-ordering principles serve as the
calibration currency at strong systems.

## Trading mapping
- **Identity of proofs = identity of strategies**: two systems with identical PnL are NOT the same
  system — different derivations carry different fragility. Intensional audit: classify your rules
  by *how* they reach conclusions, not only what they return.
- **Calibration by invariants**: you cannot prove a strategy "consistent," but you can assign
  relative strength — sample-size requirements, regime coverage, CI width are your proof-theoretic
  ordinals. The ≥0.05R/CI-excl-0 gate is a calibration gauge, not a truth certificate.
- **Reverse mathematics as research method**: for each profitable result, find the *minimal
  assumption set* that generates it. Edge attribution done right: the theorem (PnL) is equivalent
  to the axioms (assumptions) it needs — prune until you find the load-bearing ones.
- Metatheory layer: drift gates are metamathematics for your trading — they don't trade; they say
  what the trading machinery achieves and when it stops being true.
