---
name: bernoulli-ars-conjectandi
description: "Knowledge base from \"Ars Conjectandi\" (Jakob Bernoulli, 1713). Use when applying Bernoulli's frameworks for probability-as-graded-certainty, expectation, combinatorics, the law of large numbers, moral certainty, a-priori vs a-posteriori inference, or referencing the ancestor of modern certified-edge sampling gates."
---

<!-- argument-hint: [topic, framework name, or chapter number] -->

# Ars Conjectandi — Jakob Bernoulli, 1713 (Bodleian/Google scan, 361 pp)
**Author**: Jakob Bernoulli | **Pages**: ~361 | **Parts**: 5 (4 Parts + Tractatus, + French Epistola) | **Generated**: 2026-10-27

## How to Use This Skill
- **Without arguments** — load core frameworks for reference
- **With a topic** — ask about `expectation`, `law of large numbers`, `moral certainty`, `a posteriori`, `combinatorics`, `paume` — I read the relevant chapter first
- **With chapter** — ask for `ch01`–`ch05`
- **Browse** — ask "what chapters do you have?"

When you ask about a topic not covered below, I will read the relevant chapter file before answering.

---

## Core Frameworks & Mental Models

**1. Probability = graded certainty (Pars IV, Cap. I)**
Full certainty = 1 (ω); every uncertain belief is a FRACTION of it, and action must be proportional to the fraction. The ancestor of every numeric conviction rule: quantify, never verbal-stack.
→ Use when: any "how sure?" question — the answer is a number, not a mood.

**2. Expectatio — the weighted mean (Pars I, from Huygens)**
A prospect worth amounts a,b,c with equal-case counts p,q,r is worth (pa+qb+rc)/(p+q+r). Edge exists iff price ≠ expectatio. Multi-round value is RECURSIVE (condition on the next resolution point); circular self-reference is explicitly forbidden.
→ Use when: pricing setups, stake splits, path-dependent positions.

**3. A priori vs a posteriori (Pars IV, Cap. I–II)**
Where the case-structure is KNOWN → count cases. Where it is HIDDEN → "ex eventu in similibus exemplis multoties observato": take probability from long-run observed frequency. Two sources, one calculus.
→ Use when: deciding between model-derived and data-derived probabilities.

**4. The Theorem — law of large numbers (Pars IV, Cap. V)**
For a FIXED true case-ratio, observed frequency converges to it with MORAL CERTAINTY, and the required n is computable (his tables: n ≈ 25,550 for his tolerance). Pre-declared tolerance + pre-declared confidence + computable n = the sampling-gate skeleton, 1713 edition. The Theorem's one assumption — a FIXED generating ratio — is exactly what drift breaks.
→ Use when: sizing studies, judging "underpowered," planning refits.

**5. Moral certainty (certitudo moralis)**
A declared threshold above which civil life treats probability as certainty — declared BEFORE observing, not rationalized after. His own worked numbers imply the cost of tolerance: halving the band ~quadruples n.
→ Use when: setting gates (≥0.05R, CI-excl-0) or judging whether more data changes a verdict.

**6. Inverse problem — probability of causes (posed, not solved)**
From frequencies back to causes: named here, closed by Bayes/Laplace. Respect the gap: eyeballed cause-attribution is the 1713 sin, updated.
→ Use when: post-hoc "why did this work" stories creep in.

**7. Counting discipline (Pars II–III)**
Sum rule vs product rule; collapse symmetric cases before counting; multiset ÷ repeat-factorials. All probability downstream inherits counting errors.
→ Use when: building any case-space or bin/tail estimate.

**8. Skill vs chance: one calculus, two sources of p (Epistola)**
Chance games give p by counting; the paume epistle gives p by LONG observation (200–300 points differential). The first "estimate p from data, price the structure" in print.
→ Use when: moving models from simulation to live data.

## Chapter Index

| # | File | Covers | Key Frameworks |
|---|------|--------|----------------|
| ch01 | [chapters/ch01-pars1-expectation.md](chapters/ch01-pars1-expectation.md) | Pars I | Expectatio, recursion, no-circularity, fair division |
| ch02 | [chapters/ch02-pars2-combinatorics.md](chapters/ch02-pars2-combinatorics.md) | Pars II | Permutations, combinations, figurate numbers, aggregation rules |
| ch03 | [chapters/ch03-pars3-games.md](chapters/ch03-pars3-games.md) | Pars III | Game enumeration, symmetry collapse, game duration |
| ch04 | [chapters/ch04-pars4-law-of-large-numbers.md](chapters/ch04-pars4-law-of-large-numbers.md) | Pars IV | Graded certainty, LLN, moral certainty, inverse problem |
| ch05 | [chapters/ch05-tractatus-epistola.md](chapters/ch05-tractatus-epistola.md) | Tractatus + Epistola | Bernoulli numbers, quadrature, frequency estimation (paume) |

## Topic Index

- **a posteriori / frequencies** → ch04, ch05
- **certainty, graded** → ch04
- **certified-edge gate (modern echo)** → ch04
- **combinatorics** → ch02
- **drift (LLN stability assumption)** → ch04
- **duration, expected game** → ch03
- **expectation (expectatio)** → ch01, ch03
- **fair division** → ch01
- **inverse problem / causes** → ch04, ch05
- **law of large numbers** → ch04
- **moral certainty** → ch04
- **paume / skill estimation** → ch05
- **recursion** → ch01
- **symmetry collapse** → ch02, ch03

## Supporting Files

- [glossary.md](glossary.md) — key Latin terms with definitions
- [patterns.md](patterns.md) — techniques (equal-case mean, recursion, declared-tolerance n)
- [cheatsheet.md](cheatsheet.md) — Bernoulli's decision rules, modern echoes, tells & smells

---

## Scope & Limits
Covers the book's content only (OCR-grounded synthesis — 1713 typography garbles long-s as f; quotes cleaned minimally). Skill lives in trading/ because Part IV is the epistemological ancestor of the certified-edge ≥0.05R gate: declared tolerance, declared confidence, computable n — and its stability assumption is what drift gates protect. For modern formalism pair with any probability text; for Hermès ops, pair with calibrated-signal-research.
