# Cheatsheet — Axiomatic Thinking Decision Rules

| Situation | Rule | Source |
|---|---|---|
| Starting any research program | State the axiom set (fill/latency/regime assumptions) before theorems | Hilbert 1917 |
| Vague term in the config | No defining axioms = noise; implicit-define it or delete it | Agazzi |
| Post-certification anxiety | You assigned a gauge, not a truth; calibration is the product | Pohlers |
| "Why does this edge work?" | Reverse math: prune assumptions until it breaks; what's left is load-bearing | Rathjen |
| Two systems, same PnL | Not identical: audit derivation paths for fragility | Schroeder-Heister |
| Hard cross-asset problem | Framework-first (event seams, transfer structures), attack becomes natural | Weil/Petitot |
| Abstraction proposal | It must generate or forbid trades; else ornament | Giulini's line |
| Backtest claim | Ship the postulates with it; relative proof only | Boker–Dershowitz |
| Regime broke your *logic* | Bell-class refutation: rebuild reasoning for that regime, don't force old logic | Bell |
| Discretion vs. system | Formalize the formalizable; declare and bound the residue | Weingartner |
| Certifying an edge | Scope limits are part of the certification (regime, n, horizon) | Bernays |
| Old rule feeling stale | Re-found it in current formal clothing; reverence ≠ validity | Engeler |

**Lineage**: Hilbert 1917 (axiomatisches Denken) → Bernays (limits) → Gödel (absolute caps) →
Gentzen/ordinal analysis (relative calibration) → proof-theoretic semantics (intensional) →
Gandy/Gurevich (computability axioms) → this corpus (2017 centenary volumes).

**Position**: fourth pillar beside `bernoulli-ars-conjectandi` (certainty thresholds),
`montmort-jeux-de-hazard` (edge structures), `vonneumann-tgeb` (game-theoretic proofs). The
trilogy asks *what to conclude*; this corpus governs *what you may assume and how proofs relate
to assumptions*.
