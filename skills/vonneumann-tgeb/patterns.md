# Patterns — TGEB → Trading (with declared sources)

## 1. Maximin as gate discipline
Worst-case first: choose the action whose *worst* outcome is best; certify V before playing. In this operation: the ≥0.05R / CI-excl-0 gate IS a maximin certification — the edge must clear the floor against the worst distributional case. **Underpowered ≠ dead → WAIT** is the saddle-point discipline of refusing pure strategies without a saddle.

## 2. Structural randomization (the poker result)
Optimal play contains irreducible randomization — bluffing frequency is structural, not situational. Execution-level: entry timing/size noise at the margin so fill-aware counterparties cannot condition on the cadence. Predictable cadence is the Matching-Pennies leak that adverse selection farms (A-bleed ≈ 84% of cost).

## 3. Defensive strategies don't exploit mistakes — by design
vN–M prove good strategies guarantee V but don't punish opponent error (§17.10, §19.10). Separating the guaranteed floor from the unguaranteed offense overlay is exactly separating the certified edge from discretionary override: overlays may only run when the floor is intact, never INSTEAD of it.

## 4. Coalitions and side payments in market structure
n≥3: understandings + compensations are primitive. Maker rebates/fee tiers = formalized side payments stabilizing the liquidity coalition; three-body microstructure (maker, taker, rival makers) explains spread wars as coalition negotiations, not parameter tweaks. Detect essential vs inessential: is there actual cooperation surplus on this venue, or is it pure execution?

## 5. Weights ≠ power (simple games)
In weighted voting/consensus, power = pivotal (swing) count, never stake share. Audit venue/DAO/consensus governance by swing arithmetic; spot veto-players and dummies in liquidity structures before assuming influence from size.

## 6. Decomposition license, indecomposability alarm
Per-constituent certification composes when games decompose (characteristic function adds). This is the formal license for per-market spread→slip certs transferring to the port. Drift = evidence of coupling between constituents → composition invalid → port-level re-certification. Where decomposition *fails* (cross-asset event seams, OPEC→oil→BTC) is precisely where transfer edges live.

## 7. Utility is a scale, not a truth
Post-appendix: utility is any linear transform u′ = αu + β. R-units are an admissible scale; certifying in R makes results size/venue-invariant. Mixture-hygiene check: any discretionary override that prefers A over B and B over A′ with A′≡A as mixtures is utility-inconsistent — an automated self-contradiction probe for manual interventions.

## 8. Zero-sum is a scaffold, not a creed
Zero-sum formalism fits fills (someone's adverse selection is someone's edge) and misleads for cooperative surplus (mutual liquidity provisioning). Run both lenses: per-trade PnL zero-sum vs venue economics non-zero-sum. Misreading which game you're in is a category error TGEB was written to prevent.

## 9. The discrete→continuous method
Poker's solution: discrete intuition → continuum limit → closed form → interpret parameters. Same bridge as discrete fills ↔ continuous spread models; re-derive when granularity changes (1s→5s seams), never port a continuum optimum to a discrete regime unchecked.

## 10. Solutions are sets, not points (standards of behavior)
Equilibria are stable *norms* over imputation sets; regime = which standard of behavior is active. Regime shift = migration between solution sets (distribution change), not noise around a fixed optimum — the game-theoretic reading of the drift gates.
