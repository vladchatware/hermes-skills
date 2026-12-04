# Partie I: General Principles — Definitions & the Two Methods

## Core Idea
Montmort builds probability from JURIDICAL definitions: staked money has left your property ("l'argent que risque un Joueur est censé ne lui plus appartenir"); expectation ("espérance") is proportional to your "facilités" — the number of coups favorable to you — and fair division follows from equalizing expectations via equations or combination-counts.

## Frameworks Introduced
- **Definition I (the stake-frame)**: the gageure's money belongs to the game's fund, not the player — you hold a RIGHT on the fund, conditional on winning.
  - When to use: every time you price risk — you are pricing a conditional claim, not spending money.
  - How: value = your expected share of the fund under the game's conditions.
- **Espérance ∝ facilités**: "son sort sera proportionné… au nombre de coups qui lui donneront" the win — probability as counted favorable cases over total cases.
  - Worked example (grounded): Pierre bets Paul on throwing a six with one die: Pierre's chances 1 in 6, Paul's 5 in 6 — the fair odds and stakes follow from the case ratio; "x + y = C, x/y = facilités" solves by two equations.
- **Méthode analytique**: set up equations among players' expectations, solve the system (Pascal's road).
- **Seconde méthode, par les Combinaisons** (Prop. XII, p120): re-derive the same results by counting arrangements directly (Fermat's road) — "pour se faire plus facilement entendre."
- **General dice problem**: given n dice and a score condition, count favorable arrangements — the book's most general closed-form result.

## Key Concepts
- **Gageure / sorte**: the wager / the stake-share.
- **Facilités**: favorable cases — Montmort's word for numerator counts.
- **Parti**: the fair division point.
- **Coups**: trials/throws — the counting unit.

## Mental Models
- Price = expectation = case-ratio made into money; nothing else enters.
- Equations when the game's structure is recursive; combinations when it's static counting — and when it matters, do BOTH.

## Anti-patterns
- **Thinking of the stake as still yours** (psychological loss-aversion trap — he kills it in Definition I).
- **Setting up expectation equations with unequal totals** — the sums must equal the fund.

## Worked Example
The one-die six bet (p4): equations x + y = C (total stakes) and x : y = 1 : 5 (facilités) → x = C/6. Then the same wager restated for two dice (6 in 36) — showing the counting changing while the equation-shell stays fixed.

## Key Takeaways
1. Risked capital is conditionally owned — price the condition, not the feelings.
2. Expectation = facilités-ratio; every fair price is a counting argument in money-form.
3. Two independent methods on one problem = verification before publishing.
4. Generalize dice problems by arrangement-counting, not by hand-enumeration.

## Connects To
- **Bernoulli Pars I–II**: same skeleton, independent development — compare formulations.
- **Modern**: the stake-frame is position-sizing discipline; facilités are the hit-rate numerator.
