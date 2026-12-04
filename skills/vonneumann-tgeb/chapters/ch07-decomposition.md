# Ch.7 — Composition and Decomposition of Games (pp. 501–678)

## The theorem-family (Ch. IX, §41–46)
Games compose: T₁ ⊕ T₂ = play both in parallel; players may split their stakes between them. **Decomposition**: when a game splits into constituents, its characteristic function is the *sum* of the constituents'; solutions of the whole relate to solutions of the parts (§44: the product/set-theoretic structure of solution sets).

## Zero-sum extension and the moduli (§43)
Composition forces an extension of the zero-sum characteristic-function notion (the extended theory), because two zero-sum games composed are no longer zero-sum for the split players — the authors' first forced walk toward general games.

## Decomposability = modularity
- **Decomposable**: independent sub-arenas; strategy in one doesn't condition payoffs in another.
- **Indecomposable**: hidden coupling; the "constituents" interact through shared information or shared stake.
- Decomposition elements (§46) classify *how* a game couples.

## Trading mapping
- Your book is a composed game: BTC perps ⊕ equity perps ⊕ stablecoin arb. Treat venues/positions as constituents — **certify edges per constituent, then compose**, instead of one mega-model. Decomposition is the license for your per-market spread→slip certification to transfer.
- The drift gates are an indecomposability alarm: when a "constituent" starts conditioning on another (correlation break), composition is invalid and the port collapses.
- Transfer arms (OPEC→oil→BTC) are exactly cross-constituent coupling — where the decomposition theorem fails is where the transfer edge lives.
