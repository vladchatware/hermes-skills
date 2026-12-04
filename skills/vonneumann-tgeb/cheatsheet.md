# Cheatsheet — TGEB Decision Rules

| Situation | TGEB rule | Modern echo |
|---|---|---|
| Certifying any edge | Maximin: clear the worst-case floor before playing (§14, §17) | ≥0.05R + CI-excl-0 gate; underpowered → WAIT |
| Predictable execution cadence | Randomize structurally (mixed strategy, §17) | entry-time/size noise; never farmable cadence |
| Tempted to exploit a counterparty's error | Guaranteed strategies don't exploit; offense voids the guarantee (§17.10, §19.10) | overlay only on top of intact floor, never instead |
| Reading a venue's spread wars | n≥3: coalitions + side payments (§21–24) | rebates/fees = coalition terms; maker/taker/rival triangle |
| Sizing influence of big stakeholder | Weights ≠ power; count swing coalitions (§50) | pivotal arithmetic, not stake share |
| Adding a market/strategy to the port | Compose only if decomposable (§41–44) | per-market certs compose; drift = coupling alarm |
| Interpreting PnL conflicts | Zero-sum vs general: pick the right scaffold (§11.4, §56) | fills zero-sum; provisioning surplus non-zero-sum |
| Porting a model across granularities | Discrete→continuous re-derivation (§19.7) | continuum optimum ≠ discrete regime answer |
| Reading a regime change | Migration between solution sets (§4.6) | drift gate = new standard of behavior, not noise |
| Any utility/intuition dispute | Only linear-transform-invariant statements are meaningful (App.) | certify in R; mixture-consistency check on overrides |

**Lineage**: Waldegrave 1713 (mixed strategy born) → Jakob Bernoulli 1713 (moral certainty, computable n) → Daniel Bernoulli 1738 (moral expectation, log utility) → Montmort 1713 (avantage, correspondence network) → **vN–M 1944/1947 (minimax theorem, axiomatic utility, coalition theory)** → Nash 1950 (bargaining — where TGEB stops).
