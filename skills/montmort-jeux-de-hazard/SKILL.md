---
name: montmort-jeux-de-hazard
description: "Knowledge base from \"Essay d'analyse sur les jeux de hazard\" (Pierre Rémond de Montmort, 1713). Use when applying Montmort's frameworks for expectation via facilités, the stake-frame, problem of points, house-edge decomposition, first-step recursion on alternating races, the Treize/rencontres problem, or the Le Her mixed-strategy seed."
---

<!-- argument-hint: [topic, framework name, or chapter number] -->

# Essay d'analyse sur les jeux de hazard — Pierre Rémond de Montmort, 1713 (2nd ed.)
**Author**: Pierre Rémond de Montmort | **Pages**: ~220 | **Parts**: 4 (Préface + 3 Parties + appendices) | **Generated**: 2026-10-27

## How to Use This Skill
- **Without arguments** — load core frameworks for reference
- **With a topic** — ask about `problem of points`, `espérance`, `house edge`, `Le Her`, `Treize`, `Huygens`, `duration` — I read the relevant chapter first
- **With chapter** — ask for `ch01`–`ch04`
- **Browse** — ask "what chapters do you have?"

---

## Core Frameworks & Mental Models

**1. The stake-frame (Partie I, Définition I)**
"L'argent que risque un Joueur est censé ne lui plus appartenir" — staked money leaves your property; you hold a conditional RIGHT on the fund. Price the claim, not the feelings.
→ Use when: sizing anything; kills loss-aversion at the definitional level.

**2. Espérance ∝ facilités (Partie I)**
Expectation is proportional to your counted favorable cases ("le nombre de coups qui lui donneront" the win). Fair price = case-ratio in money-form.
→ Use when: any static pricing; the numerator is always a count.

**3. Two-method verification (Partie I)**
Analytic (equations over expectations) vs combinatorial (counting arrangements) — compute twice, independently; disagreement = model bug. Montmort's Prop. XII re-derives everything "par les Combinaisons."
→ Use when: capital-bearing numbers.

**4. House-edge decomposition (Partie II)**
Compute each side's espérance under the full rules; the edge IS the rule-asymmetry; luck nets to zero. Quinquenove/Bassette treated as venue economics.
→ Use when: exchange fees, maker/taker, protocol take-rates.

**5. Circulating-state recursion (Jeu de l'Espérance)**
Token-passing games are state machines: state = who holds what; solve by equations per state — Markov reasoning avant la lettre.
→ Use when: inventory/marking/queue processes.

**6. First-step recursion with alternation (Partie III, Huygens' five)**
Pierre (needs 6) vs Paul (needs 7), Pierre throwing first → Pierre ≈ 30/67 despite first move. Turn-order is a state variable; first-step analysis makes it mechanical.
→ Use when: races, queues, latency advantage.

**7. Le Her — the mixed-strategy seed (final Problèmes à résoudre)**
Some adversarial games have NO pure optimum; Waldegrave's 1714 response mixes with equalizing weights — the first documented minimax equilibrium.
→ Use when: any adversarial protocol where a predictable rule is exploitable.

**8. Open problems as scheduler**
Treize (→ rencontres, 1−1/e) and Le Her were published unsolved, recruiting solutions by correspondence. State precisely, propose partially, invite attack.
→ Use when: running a research program.

**9. Primary-source norm (Préface + appendix)**
Pascal's 24 Aug 1654 letter printed whole; debts named. Quote, credit, extend.
→ Use when: building on others' work.

## Chapter Index

| # | File | Covers | Key Frameworks |
|---|------|--------|----------------|
| ch01 | [chapters/ch01-preface-origins.md](chapters/ch01-preface-origins.md) | Préface | Genealogy: Pascal 1654, Fermat's combinatorics, Huygens 1657 |
| ch02 | [chapters/ch02-partie1-principles.md](chapters/ch02-partie1-principles.md) | Partie I | Stake-frame, facilités, two methods, general dice problem |
| ch03 | [chapters/ch03-partie2-card-games.md](chapters/ch03-partie2-card-games.md) | Partie II | House-edge, circulation recursion, Treize/rencontres |
| ch04 | [chapters/ch04-partie3-correspondence.md](chapters/ch04-partie3-correspondence.md) | Partie III + letters | Huygens' five, Pascal–Fermat verbatim, Le Her, durée |

## Topic Index

- **alternation / turn order** → ch04
- **avantage / house edge** → ch02, ch03
- **espérance** → ch02, ch04
- **facilités (favorable cases)** → ch02
- **first-step recursion** → ch04
- **Huygens' five problems** → ch04
- **Le Her / minimax seed** → ch04
- **marking / inventory loops** → ch03
- **mixing strategies** → ch04
- **open problems** → ch01, ch04
- **Pascal–Fermat letters** → ch01, ch04
- **problem of points** → ch01, ch04
- **rencontres (coincidences)** → ch03
- **stake-frame** → ch02
- **Treize** → ch03, ch04
- **two-method verification** → ch02

## Supporting Files

- [glossary.md](glossary.md) — French terms with definitions
- [patterns.md](patterns.md) — techniques incl. two-method verification
- [cheatsheet.md](cheatsheet.md) — decision rules, modern echoes, tells & smells

---

## Scope & Limits
Covers the book's content only (grounded in the Internet Archive scan's text layer; OCR garbles long-s as f — quotes lightly cleaned). Sibling volume to `bernoulli-ars-conjectandi` (same year, 1713): Montmort organizes and applies, Bernoulli generalizes and grounds. Pair both with `calibrated-signal-research` for the modern sampling-gate machinery.
