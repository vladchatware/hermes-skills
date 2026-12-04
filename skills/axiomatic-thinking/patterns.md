# Patterns — Axiomatic Thinking → Trading (source-cited)

## 1. Fachwerk first (Hilbert 1917)
Frameworks before signals. Every research program states its axioms — what is assumed about
fills, regimes, counterparties — *before* generating theorems (signals). The plan-of-record is a
conceptual framework, not a strategy list.

## 2. Implicit definition discipline (Agazzi/Hilbert)
Define primitives by the role they play in your axiom system: "regime" = whatever satisfies your
classifier's axioms; "edge" = whatever clears the certification axioms. If a term has no
defining axioms in your config, it is noise, not vocabulary.

## 3. Calibration, not consecration (Pohlers)
Absolute certainty is Gödel-barred; relative strength is measurable. You never prove a strategy
"true" — you assign its gauge (n, CI width, regime coverage). Certification = ordinal assignment.
**Underpowered ≠ dead → WAIT** is calibration output.

## 4. Reverse-mathematics attribution (Rathjen)
For each certified edge, descend to the minimal assumption set that generates it. The PnL theorem
is equivalent to its load-bearing axioms; prune until pruning breaks it. This is how you know
what a drift regime actually invalidates.

## 5. Intensional audit (Schroeder-Heister)
Same-PnL systems are not the same system. Audit the *derivation path* — which features, which
sequence, which logic — not just outputs. Fragility lives in the path, not the PnL.

## 6. Weil/Petitot framework strategy (→ transfer arms)
Hard problem (cross-asset edge)? Don't attack directly. Build the framework — event seams,
propagation lags, transfer structures — in which such edges "appear naturally." OPEC→oil→BTC is
a cohomology-first program.

## 7. Principled forgetting (McLarty/Grothendieck)
Abstraction earns its keep by dropping structure that blocks composition. Cross-market transfer =
forget what makes each market local, keep the seam structure. If the abstraction neither
generates trades nor forbids trades, it is ornament (Giulini's test).

## 8. Church-Turing hygiene for backtests (Boker–Dershowitz)
A backtest proves only relative to its postulates (fill model, latency, queue). State them or the
proof is vacuous. The Oct 25 fill-convention incident = unstated postulate discovered the hard
way. Every replay harness ships its axiom list.

## 9. Axioms can refute logic (Bell)
A domain discovery can overturn a decision-logic axiom you never questioned (e.g. "the book
refills after a sweep"). When a regime breaks your logic — not just your parameters — treat it as
a Bell-class refutation: rebuild the logic intuitionistically for that regime (survive on what's
provable there), don't force classical reasoning.

## 10. Declare the residue (Weingartner)
Formalize the formalizable fraction; bound the non-propositional remainder explicitly.
Discretionary overlay = the unaxiomatizable part of the book — legal only inside its declared
boundary, never silently mixed with the formal layer.

## 11. Scope limits are outputs, not footnotes (Bernays)
Every framework ships with its reach limits as first-class results: this edge is certified
*within* this regime, this n, this horizon. A certification without stated scope is unfinished.
