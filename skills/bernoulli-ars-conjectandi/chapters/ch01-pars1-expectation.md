# Pars I: De Expectatione (Huygens' Expectation, Reconstructed)

## Core Idea
The fair value of an uncertain prospect (expectatio) is the weighted mean of its outcomes under equal-case counting — and a game's value is found RECURSIVELY, by conditioning on the next decision point, never by replaying the whole game.

## Frameworks Introduced
- **Expectatio (expectation)**: if you gain amounts `a, b, c...` with equal case-counts `p, q, r...`, the prospect is worth `(p·a + q·b + r·c)/(p+q+r)`.
  - When to use: pricing any lottery, stake split, or repeated bet.
  - How: enumerate equally-possible cases (casus aeque faciles), weight each payoff, average.
- **Zero-circularity rule (regula prohibitionis)**: never price a game in terms of expectations of the SAME game whose price you are computing; each refinement must strictly approach the answer.
- **Recursion on rounds**: break a multi-round game at the point where the next throw resolves one branch; value = (fair chance of A winning)·(A's standing value) + (fair chance of B)·(B's standing value).
  - Worked example (grounded): "ut aequam expectationem nanciscar ad 3 vel 7 solidos obtinendos" — with equal odds of 3 vs 7 solidi, the fair stake is 5; tilt the odds and reweight, do not re-argue the game.
- **Partnership division (de sortito sociorum)**: players with unequal skill are modeled by giving each a case-count proportional to their score so far.

## Key Concepts
- **Casus aeque faciles**: equally-possible cases — the substrate of all probability here.
- **Alea**: the die/casual event; what randomness is called before "probabilitas" takes over.
- **Sors**: the share/lot allocated to a player.
- **Aequa aestimatio**: fair valuation — the game price at which nobody has an edge.

## Mental Models
- Think of value as case-counting made financial: counts → weights → weighted mean.
- "Use recursion when the game tree is long; use direct counting when it is short."
- Edge exists only when market price ≠ computed expectatio — a 1713 statement of no-arbitrage.

## Anti-patterns
- **Iterating expectations circularly**: refinement that doesn't converge (explicitly forbidden by the rules of the proposition sequence).
- **Counting cases that are not equiprobable** as if they were — the classic wrong answer to the dice-problem class.

## Worked Example
Stake division with 3 needed wins: A needs 1, B needs 3. Imagine 4 continuations (each player equally likely to win each round): A wins immediately in half; in the rest, value = B's share recursively. Result: A : B = 3 : 1 (Fermat/Pascal division problem, reproduced by Huygens' propositions I–IV and cited in the Pars I preamble).

## Key Takeaways
1. Price uncertainty as a weighted mean over EQUAL cases; never over raw outcomes.
2. Multi-round value is recursive; condition on the next resolution point.
3. A bet has an edge iff price ≠ computed expectatio — quantify, don't vibe.
4. Never let a valuation reference the valuation itself (convergence discipline).

## Connects To
- **Pars II**: supplies the counting machinery (combinations) that Pars I assumes.
- **Expected-R (modern)**: expectatio with payoffs in R-units and empirical frequencies as weights — exactly how the certified-edge gate prices a setup.
