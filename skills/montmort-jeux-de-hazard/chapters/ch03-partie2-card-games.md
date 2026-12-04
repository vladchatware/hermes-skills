# Partie II: The Card Games — Quinquenove, Espérance, Bassette, Treize

## Core Idea
Part II drags the machinery into the 18th-century casino: real card games with banking structures, sequential dealing, and player asymmetries — Quinquenove (dice+bank), the Jeu de l'Espérance (token-circulation patience), Bassette, Treize (the "coincidence" game that ends the section open).

## Frameworks Introduced
- **Banked-game house-edge decomposition**: for each game, the structure is banker vs punters with rule asymmetries; the analysis computes each side's expectation and the house's structural take.
  - When to use: any venue/protocol with structural fees or rule asymmetries — exchanges, makers vs takers.
  - How: enumerate the deal states, compute each side's espérance from case counts, difference them — the edge is the asymmetry, not the luck.
- **Token-circulation expectation (Jeu de l'Espérance, p144)**: players hold jetons; each throw of two dice moves payments around the table; value = recursive expectation over a circulating state.
  - Worked example (grounded): "celui qui a le dé amène un as, il donne un jetton à celui qui est à sa…" — ace = pass a token left, per the convention; the whole game is a Markov chain avant la lettre, solved by the analytic method's equations.
- **Coincidence games (Treize)**: deal until a card's rank matches its deal-position; the question "qui a l'avantage, celui qui tient les cartes?" is left PROPOSED — the first published statement of what became the "problème des rencontres" (hat-check problem), closed later at 1 − 1/2! + 1/3! − … → 1 − 1/e.
- **Bassette**: banking card game; Montmort computes the punters' disadvantage under its dealing rules.

## Key Concepts
- **Cornet**: the dice cup (Quinquenove's dealing device).
- **Jetons**: tokens — the state variables of circulation games.
- **Le tailloir / plans**: Bassette's layout terms.
- **Avantage**: structural edge — what the analysis isolates.

## Mental Models
- Every "unlucky" streak story is mispriced asymmetry; compute the avantage and the story dies.
- Circulation games = Markov chains: your next payout depends only on the current token/throw state.

## Anti-patterns
- **Reading house games as beatable by luck-management** — the avantage is structural; only rule asymmetries can be traded on, and only if you're the bank.
- **Leaving symmetric-looking games unsolved when a recursion exists** (the Treize delay was pure correspondence-bandwidth).

## Worked Example
Quinquenove's opening (p137): Pierre holds the cornet; Paul "mettra d'abord au jeu" a stake; the analysis then walks the Raffle states (point established → 5/9 hits re-stake, others pass) — computing when the ponte may withdraw versus forced re-stake, i.e., an optional-continuation premium inside a 1713 dice game.

## Key Takeaways
1. Structural edge lives in rule asymmetries — find them by computing both sides' espérance.
2. Circulation/token games are state machines; solve by recursion over states.
3. Treize's open statement seeded the rencontres problem — publishing open problems recruits solvers.
4. "Beatable game" is a claim about asymmetries, not streaks.

## Connects To
- **ch02**: consumes Part I's definitions and both methods.
- **Bernoulli Pars III**: sibling game-by-game treatment; Bernoulli's are mostly dice, Montmort's mostly cards — together, the full 1713 casino.
- **Modern**: maker/taker economics = avantage analysis; Treize = inclusion-exclusion's first win.
