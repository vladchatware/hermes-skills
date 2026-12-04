# Ch.3 — Zero-Sum Two-Person: The Main Theorem (pp. 85–168)

## The theorem (§17.6, the book's core)
Every finite two-person zero-sum game has a value V and optimal **mixed** strategies such that neither player can improve by deviating: the *Minimax (Main) Theorem*. Formally via (17:*) — the minorant/majorant games (§14.2, §17.4) sandwich every game between two strictly-determined ones; equality of their bounds is the theorem. Proof rides on convexity + the theorem of supporting hyperplanes (§16).

## Saddle points and pure strategies (§13–14)
A **saddle point** = a matrix entry that is row-minimum and column-maximum: both players' pure choices coincide, game is "strictly determined" (Chess, §15 — by induction, perfect information ⇒ saddle). Without one, pure play oscillates: Matching Pennies (§18.4) — any predictable pure strategy is exploited.

## Mixed strategies = deliberate randomization (§17.1–17.3)
The two elementary examples (§17.1): randomizing *obligatorily* — the mixed strategy is not psychological caprice but the unique defense against being predicted. **This is Waldegrave's 1713 Le Her solution, generalized and proved.**

## Defensive, not offensive (§17.10, §19.10)
- Good strategies guarantee V but *"will (in general) not get the maximum out of the opponent's (possible) mistakes — i.e. they are not calculated for the offensive"* (19.10.3). Exploiting error requires abandoning the guarantee.
- §17.10 "Mistakes and their consequences": errors are priced; a theory of offense "is not possible" without giving up defensive certainty.

## Trading mapping
- Maximin thinking = your WAIT gate: certify the worst-case edge (≥0.05R, CI excl. 0) before committing. **Underpowered ≠ dead → WAIT** is a saddle-point discipline.
- Randomize execution timing/size at the margin — predictable cadence is a Matching-Pennies leak that adverse-selection desks farm (your A-bleed, 84% of cost).
- Guarantee-first, exploit-second: never let an exploitation overlay void the defensive floor.
