# Ch.4 — Poker, Bluffing, and the Discrete→Continuous Method (pp. 169–219)

## Why poker is the worked example (Ch. IV)
Poker compresses everything TGEB cares about: hidden information, **bluffing as equilibrium necessity** (not deviance), and bidding as signaling. §18 warms up with generalized Matching Pennies and "slightly more complicated games" — where chance moves and imperfect information interact (§18.6–18.7: *even with chance, imperfect information changes optimal play*).

## The poker model (§19)
Simplified two-player poker: hands drawn from a distribution, one bid round, fold/call/see. §19.5 defines strategy spaces; §19.7 passes *"from the discrete to the continuous problem"* — the limit of many hands/bid sizes turns the matrix game into a continuum, solvable in closed form. §19.8–19.9 derive the optimal strategies; §19.15 describes **all** solutions.

## What the solution says (§19.9–19.10, 49 "Bluff" hits in text)
- Optimal play bluffs with a **structural frequency**, independent of the hand's honesty — bluffing is the mixed-strategy component that keeps the opponent's information sets uninformative.
- The defensive guarantee again: the solution never chases the opponent's mistakes (§19.10.3); offense is a different, unguaranteed problem.

## The methodological pattern (the real payload)
Discrete intuition → continuum limit → closed-form solution → interpret parameters. This is exactly how continuous-limit microstructure models (spread as adverse-selection price) relate to discrete fills.

## Trading mapping
- Your entry cadence must contain irreducible noise: a *structural bluff frequency* so fill-aware counterparties can't condition on you.
- Bid/ask posting is poker's bidding round: quotes are signals; widen = fold, tighten = raise — frequency structure matters more than any single quote.
- Certify limits in the continuum, execute in the discrete — and re-derive when granularity changes (your 1s→5s horizon seams).
