# Patterns & Techniques — Montmort

## Juridical Stake-Frame
**When to use**: pricing any risk position.
**How**: once staked, capital belongs to the fund; you hold a conditional claim on it — value = expected fund-share.
**Trade-offs**: kills loss-aversion distortions; abstracts away stop-out psychology (pair with modern position-sizing rules).

## Equations-over-Expectations (Analytic Method)
**When to use**: recursive games (alternation, circulation, re-stakes).
**How**: one unknown per game-state; value-state = Σ prob × value-next-state; solve the linear system.
**Trade-offs**: general and verifiable; state count explodes without symmetry collapse.

## Combination-Counting (Combinatorial Method)
**When to use**: static case-spaces.
**How**: count facilités/total coups directly; cross-check the analytic result.
**Trade-offs**: fast where enumeration is small; unusable for long recursion.

## Two-Method Verification
**When to use**: any publishable or capital-bearing number.
**How**: compute twice by independent methods; disagreement = model bug, not rounding.
**Trade-offs**: costs a second derivation; catches whole error-classes single derivations never will.

## House-Edge Decomposition
**When to use**: venue/protocol pricing.
**How**: compute each side's espérance under the rules; edge = the asymmetry; luck nets to zero.
**Trade-offs**: requires full rule visibility; silent on counterparty behavior outside the rules.

## Circulating-State Recursion
**When to use**: token/position-passing games (Jeu de l'Espérance).
**Who not to apply**: —
**How**: state = who holds what; transition = die/card rule; solve espérance per state by the analytic method.
**Trade-offs**: Markov-clean; state space grows combinatorially with players×tokens.

## Open-Problem Publishing
**When to use**: research programs.
**How**: state the problem precisely, propose partial results, invite rebuttals in correspondence.
**Trade-offs**: recruits solvers and citations; risks being scooped (Waldegrave took Le Her).
