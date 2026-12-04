# Cheatsheet — Montmort's Decision Rules

| Situation | Montmort's rule | Modern echo |
|---|---|---|
| Pricing any wager | Stake leaves your property; price the conditional claim | Position-sizing over P&L, not feelings |
| "Who has the edge here?" | Compute both sides' espérance; edge = asymmetry | Maker/taker and fee-tier economics |
| Recursive game | Equations over states; solve the system | Path-dependent valuation |
| Static case-space | Count facilités directly | Hit-rate numerators |
| Big number at stake | Derive twice (analytic + combinatoric) | Independent-method verification |
| Alternating-turn race | First-step recursion; turn is part of the state | Queue position, latency advantage |
| Circulating game | State machine over who-holds-what | Inventory/marking loops |
| Adversarial, no pure fix | Mix with equalizing weights (Le Her seed) | Randomized execution |
| Unsolved but stated well | Publish the open problem | Research backlog as bait |

**Tells & smells**
- "I feel the game is due" → the avantage is structural; feelings aren't in the equations.
- A recursion whose states don't include WHOSE TURN it is → wrong on the first step.
- One method, one answer, no cross-check → house money on a single derivation.
- Pure rule in an adversarial game → exploitable; Le Her says mix.
- "Beatable house game" claim → recompute both sides; the bank's asymmetry usually ends it.

**One-sentence core**: price the conditional claim, compute both sides, verify by two methods, mix when pure rules lose — and publish what you can't solve.
