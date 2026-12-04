# hermes-skills — skill tap

Curated process knowledge for [Hermes Agent](https://hermes-agent.nousresearch.com): trading ops & audits, probability/decision knowledge bases, and formal-math study workflows. Field-tested, not toy calculators.

## Install

```bash
hermes skills tap add vladchatware/hermes-skills
hermes skills search trading
hermes skills install vladchatware/hermes-skills/trading-discipline
```

## What's inside

**Trading ops & audit** — how to actually run, audit, and trust a systematic trading operation:
- `trading-discipline` — don't overtrade, position management, impulsive-action prevention
- `statistical-integrity-audit` — when fills diverge from backtest, or a bug is found
- `strategy-claim-audit` — reduce "this bot makes $810/day" claims to falsifiable links and measured verdicts
- `market-data-integrity` — data gaps, stale pipelines, suspect ML labels; store & heal procedures
- `cpvc-backtesting` — Combinatorial Purged Cross-Validation for signal evidence
- `binance-api` — REST API reference: HMAC-SHA256 signing (bash + Python), endpoints, rate limits

**Probability & decision knowledge bases** — primary-source distillations:
- `bernoulli-ars-conjectandi` — Jakob Bernoulli, *Ars Conjectandi* (1713)
- `montmort-jeux-de-hazard` — Pierre Rémond de Montmort, *Essay d'analyse sur les jeux de hazard* (1713)
- `vonneumann-tgeb` — von Neumann & Morgenstern, *Theory of Games and Economic Behavior*
- `axiomatic-thinking` — Ferreira, Kahle & Sommaruga (eds.), *Axiomatic Thinking I & II*

**Formal-math & complexity study workflows:**
- `math-lean-study` — study/verify Lean proof repos: incremental checking, no-full-compile doctrine
- `eth-subexp-sat` — structured study of the "ETH is False" SAT preprint

## Trust

New taps start at `community` trust — skills run through Hermes' standard security scan on install. All skills here are self-contained markdown + stdlib Python; no network calls at load time, no credentials, no telemetry.
