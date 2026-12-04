# Tractatus de Seriebus Infinitis (+ Epistola Gallicè de Ludo Pilae Reticularis)

## Core Idea
Two appendixes, one by fate: the Tractatus turns infinite series into computation tools (sums of powers, area/arc-length quadratures — the birthplace of the Bernoulli numbers), while the French Epistola applies expected-value reasoning to REAL sports where skill dominates — the first frequency-based estimation of an unknown probability in print.

## Frameworks Introduced (Tractatus)
- **Power-sum series**: sums of integers, squares, cubes, … of n terms, with finite-difference tables generating coefficients — later readers (de Moivre, Euler) name these coefficients the Bernoulli numbers.
- **Finite-sum-to-infinite-series bridge**: a finite sum with undetermined last term becomes an infinite series whose partial sums express areas ("Usus in Quadraturis Spatiorum & Rectificationibus Curvarum") — Basel problem machinery (harmonic-type series, ∑1/n² context).
- **Ratio-based term generation**: successive-term ratios (r + i … forms) generate arbitrary progressions; sums follow from telescoping differences.

## Frameworks Introduced (Epistola, French, ~1713 letter on jeu de paume)
- **Frequency-based estimation**: "deux hommes, qui jouent à la paume: on les observe long-temps, & on remarque que l'un gagne 200 ou 300 coups…" — from a long record of observed wins, estimate each player's probability of winning a point, then compound to game/match odds.
  - When to use: whenever probabilities are unknown a priori and only outcomes are observable.
  - How: estimate the per-point p from the observed win ratio; propagate through the recursive game structure (Pars I style).
  - Why it matters: this is the inverse problem of Part IV made CONCRETE — practice runs ahead of theory (Bayes formalizes it 50 years later).
- **Skill-weighted alea**: chance games give p by counting; skill games give p by observation — two sources, one calculus.

## Key Concepts
- **Bernoulli numbers (pre-name)**: power-sum coefficients, computed here by recursive tables.
- **Quadrature**: area/arc-length computation via series summation.
- **Coups observés**: observed points in paume — the empirical substrate for p̂.

## Mental Models
- Tables, not derivations: both appendixes compute by building small tables and extending them recursively.
- "If the structure is known, count; if only outcomes are known, observe long." — the Tractatus serves the first, the Epistola the second.

## Anti-patterns
- **Small observed samples for skill estimation**: the paume reasoning only works with long observation — the same n-computability lesson as Part IV.
- **Confusing convergence of series with validity of term-by-term manipulation** (the era's open pitfall).

## Worked Example
Paume handicapping: player A observed winning ~2/3 of points over a long series → per-point p ≈ 2/3; propagate through the point-game recursion (win 2 consecutive-ish points per game structure) to get match odds and the fair HANDICAP (how many points B receives). This is handicapping as an estimation problem — probabilities from frequencies, stakes from recursion.

## Key Takeaways
1. Bernoulli numbers begin here as computation tables for power sums.
2. Series = infinite arithmetic: finite methods extended, areas computed as sums.
3. The Epistola is the first "estimate p from data, then price the game" — applied statistics avant la lettre.
4. Skill games and chance games share one calculus; only the source of p differs.

## Connects To
- **Pars IV**: the Epistola enacts what Part IV theorizes (a-posteriori probability).
- **Modern transfer arms (OPEC→oil→BTC)**: event-conditioned estimation = the paume pattern at scale — observe long, estimate conditional p, price the structure.
