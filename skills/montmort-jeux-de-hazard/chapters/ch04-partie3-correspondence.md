# Partie III + the Correspondence: Huygens' Five Problems, Pascal–Fermat, Le Her

## Core Idea
Montmort closes the volume by (1) solving Huygens' five proposed problems (Prop. XXXVII+, p184), (2) printing the Pascal–Fermat letters that founded the field, and (3) ending with PROBLÈMES À RÉSOUDRE — Treize and Le Her — whose proposed-solution-and-rebuttal cycle with Montmort's correspondents midwifes the mixed-strategy idea.

## Frameworks Introduced
- **Huygens' five, solved**: e.g. Problem I (grounded): "Pierre & Paul jouent ensemble avec deux dés. Pierre gagnera en amenant six, & Paul en amenant sept. Chacun…" — alternating throws, first to hit their own number wins: race-with-alternation, solved by first-step recursion (p(p Paul throws first) computed case-wise over the two dice).
  - When to use: any race where players act alternately with different success conditions.
  - How: first-step analysis — value at a state = Σ over that state's next outcomes; alternate players flip the recursion.
- **Primary-source citation norm**: Pascal's letter of 24 August 1654 printed whole ("sa Lettre du 24. Aoust 1654… elle s'adresse à M. Fermât") — the problem-of-points solution from the horse's mouth.
- **Le Her (the mixed-strategy seed)**: the proposed problem's card-transfer game where both players must sometimes randomize; Waldegrave's 1714 solution (responding to this challenge) is the first documented minimax/mixed-strategy equilibrium.
  - When to use: any adversarial situation where a pure rule is exploitable.
  - How: find the mixing probability that equalizes the opponent's option-values.
- **Duration-of-play problems**: Nicolas Bernoulli's contributions to expected game length — the ancestor of expected-holding-time and first-passage computations.

## Key Concepts
- **Problèmes à résoudre**: the book's final section — published open problems as correspondence bait.
- **Course alternée**: alternating-turn race structure (Huygens I).
- **Le Her**: two-player card-transfer game; the era's hardest open game.
- **Durée du jeu**: expected number of rounds to absorption (ruin/duration family, via the Bernoulli correspondence).

## Mental Models
- Open problems are the field's SCHEDULER: publish what you can't solve, let the network iterate.
- In alternating races, whose turn it is IS part of the state — first-step analysis makes turn-taking mechanical.
- When pure strategies lose in expectation either way, mix — and pick mixing weights so neither deviation pays.

## Anti-patterns
- **Solving a race game ignoring alternation order** — the recursion's first step is wrong, everything downstream too.
- **Seeking a pure "best rule" in adversarial games** — Le Her proves some games have none; exploiting a predictable opponent is the whole edge.

## Worked Example
Huygens I end-to-end (p184, grounded): two dice; Pierre wins on 6, Paul on 7; Pierre throws first. Count: P(6 in one throw) = 5/36, P(7) = 6/36. First-step recursion with alternating turns yields Pierre's winning share ≈ 30/67 (0.448) despite moving first — his worse target outweighs the turn advantage; the fair stake-split follows directly.

## Key Takeaways
1. First-step recursion over alternating states solves all turn-race games.
2. Print sources verbatim; solve ancestors' problems before your own.
3. Le Her: some games REQUIRE mixing — the seed of minimax, 1713→1714.
4. Expected duration is a first-class output, not an afterthought.

## Connects To
- **ch02**: the analytic method applied at full power.
- **Bernoulli Pars III–IV**: Huygens lineage shared; Bernoulli's LLN is the statistical twin of Montmort's combinatorial depth.
- **Modern**: mixing = randomized execution; duration = expected holding time; alternation = queue-position advantage.
