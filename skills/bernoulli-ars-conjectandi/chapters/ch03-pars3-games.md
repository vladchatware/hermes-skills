# Pars III: Ludi Aleae — Probability Applied to Real Games

## Core Idea
Twenty-four named games of chance solved end-to-end: Pars III is the first systematic application of expectation-plus-counting to real games, including games where the "cases" are drawn sequentially and observed frequencies must be handled.

## Frameworks Introduced
- **Game-tree enumeration by proposition**: each game (Pharaon, Jestus, Pilleus, Trianula, pairs of dice, stacks...) gets: state space → case counts per branch → expectatio per branch → fair stake/odds.
  - When to use: any discrete sequential-risk pricing.
  - How: fix the stage, count branches, recurse; collapse symmetric branches first.
- **Duration-of-game expectation**: expected number of rounds until resolution — the ancestor of expected-holding-time reasoning.
- **Odds-statement discipline**: conclusions stated as fair ratios ("as many to as many") before any stake arithmetic.

## Key Concepts
- **Pharaon (Farbid)**: banker's game with card ranks; the chapter's most repeated worked case.
- **Jactus / tesselae**: two/three-dice point games — the case-count substrate (36 / 216).
- **Pila / pilae ludus**: ball games where skill enters; bridge to asymmetric skill weights (cf. the Epistola).

## Mental Models
- Treat each game as a small market: compute the fair price, compare to the offered one, decide.
- Symmetry collapse before counting: 216 throws are really ≤ 56 outcome-classes.

## Anti-patterns
- **Counting throws (orderings) instead of outcome-classes** — inflates some branches, deflates others.
- **Pricing the whole game at once** instead of stage-by-stage recursion.

## Worked Example
Grounded register: "primi Aⱼ, secundi Bⱼ, tertiij C..." — three-player rank games where each player's chance is assigned by case-counts proportional to position, then the 3-way stake split follows from expectatio ratios (the direct ancestor of N-way pot-equity splits).

## Key Takeaways
1. Real games = state space + counts + recursion; nothing more is needed.
2. Collapse symmetric cases before counting, or the numbers lie.
3. Expected game DURATION is as computable as expected payoff.
4. Every game solution doubles as a market-pricing template.

## Connects To
- **Pars I/II**: consumes the expectation rules and the counting toolkit.
- **Pars IV**: the games supply the a-priori probabilities whose a-posteriori recovery is Part IV's theme.
- **Modern**: session-EV and game-duration ≈ trade-frequency and expected holding time.
