# vladchatware Hermes Skills — Index

Curated skills for [Hermes Agent](https://hermes-agent.nousresearch.com/docs), published as **one repo per skill** so you can install exactly what you need.

## Individual skill repos

| Skill | Category | What it does |
|---|---|---|
| [trading-discipline](https://github.com/vladchatware/trading-discipline) | Trading Ops | Core trading discipline: position sizing, overtrade guards, loss-streak protocol |
| [statistical-integrity-audit](https://github.com/vladchatware/statistical-integrity-audit) | Trading Ops | Audit fills/pipelines vs backtest assumptions; catch leakage & survivorship bias |
| [strategy-claim-audit](https://github.com/vladchatware/strategy-claim-audit) | Trading Ops | Adversarial audit of claimed strategy edges against the data |
| [market-data-integrity](https://github.com/vladchatware/market-data-integrity) | Trading Ops | Kline store gap-healing, data-source validation, stale-pipeline detection |
| [cpvc-backtesting](https://github.com/vladchatware/cpvc-backtesting) | Trading Ops | Combinatorial Purged Cross-Validation for signal backtests |
| [axiomatic-thinking](https://github.com/vladchatware/axiomatic-thinking) | Probability KB | Knowledge base from *Axiomatic Thinking I & II* (Ferreirós et al.) |
| [bernoulli-ars-conjectandi](https://github.com/vladchatware/bernoulli-ars-conjectandi) | Probability KB | Knowledge base from *Ars Conjectandi* (Jakob Bernoulli, 1713) |
| [montmort-jeux-de-hazard](https://github.com/vladchatware/montmort-jeux-de-hazard) | Probability KB | Knowledge base from *Essay d'analyse sur les jeux de hazard* (Montmort) |
| [vonneumann-tgeb](https://github.com/vladchatware/vonneumann-tgeb) | Probability KB | Knowledge base from *Theory of Games and Economic Behavior* |
| [math-lean-study](https://github.com/vladchatware/math-lean-study) | Formal Math | Study/verify openai/math repo preprints and Lean proofs |
| [eth-subexp-sat](https://github.com/vladchatware/eth-subexp-sat) | Formal Math | Study skill for OpenAI's *Exponential Time Hypothesis* work |

## Install

One command per skill — no tap needed (auto-discovered via skills.sh). Each skill lives at its repo's root:

```bash
hermes skills install vladchatware/<skill-name>
```

Or register the index repo as a tap for `hermes skills search` browse-ability:

```bash
hermes skills tap add vladchatware/hermes-skills
```

Every skill passes the Hermes security scanner at `community` trust — installs are clean with no `--force` needed.

## Not included here

- `binance-api` — local-only; its core content (API-key signing workflows) is a security-scanner hard block by design. Ask in an issue if you want it shared another way.
- Personal operations skills (decision diaries, private data sourcing) — never published.
