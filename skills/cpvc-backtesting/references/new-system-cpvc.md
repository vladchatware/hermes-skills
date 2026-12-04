# CPVC on the NEW data foundation (supersedes the harness in SKILL.md)

**2026-09-21.** The harness described in `SKILL.md` is bound to the legacy world
and is not the validation path for work built on the clean futures store.
The **approach** stands; the implementation does not.

## Measured defects of the legacy harness

- Loads bars from `~/.hermes/5m-catchup/klines.db`, which mixes **three venues and
  two volume units**: a June-2026 bulk seed of Binance **spot** klines storing
  **quote (USDT)** volume, **Hyperliquid**-derived 5m candles that overwrote rows
  between 2026-06-22 and 2026-08-22, and **futures** REST gap-fills storing
  **base (BTC)** volume. Verified: closes match the official spot dump exactly for
  2018 (`diff 0.000000`) and match neither spot nor futures in Aug-2026.
- Its "4-fold CPVC" is **four sequential walk-forward blocks**, not combinatorial
  purged CV: no C(N,k) splits, no purge across label spans, no embargo
  accounting, no selection-bias control.
- No PBO / deflated-Sharpe, so a 36-config grid cannot be screened for selection
  artifacts — the exact failure mode a fan-out invites.
- ⚠️ It **aborts the process** on the second `BacktestEngine()`: Nautilus
  initialises a global Rust logger once, so per-fold engine creation dies with
  `Abort trap: 6` —
  `Failed to initialize logging: attempted to set a logger after the logging system was already initialized`.
  Fix: one engine per process, then `reset()` + `clear_strategies()` +
  `clear_data()` between runs (verified working, ~3 s per 4-fold config on 20k bars).

## Use instead

`~/.hermes/data/futures/cpvc_event_engine.py`

- bars: `~/.hermes/data/futures/klines_futures.db` — one venue (`binance-futures-um`),
  explicit units (`volume_base` BTC / `volume_quote` USDT), `taker_buy_base`, provenance table;
- events: first touch of the prior day's H/L on 5m, regenerated from the store;
- outcomes: **net R**, conservative intra-bar rule (stop assumed hit before target
  in the same bar), fees charged in R (`2 * fee_per_side * price / stop_distance`);
- CPVC: N=6 contiguous groups, k=2 test groups → C(6,2)=15 splits / 5 paths, with
  purge of training events whose outcome window meets the test span and an
  embargo of one horizon after it;
- selection control: **PBO** (share of splits where the in-sample-best config
  lands below the OOS median) plus the OOS percentile of the IS-best config.

Runtime ≈ 2 minutes for 36 configs × 7,637 events over 701,280 bars.

## Result on the first hypothesis (H1: level touches are tradable)

0/36 configurations positive on the full sample; best `follow/k2.0/tp2.0/all`
at **−0.481 R** per event; grid mean −1.346 R. CPVC: **PBO 0.143**, mean OOS
percentile of the IS-best config **0.772** (ranking partially generalises) but
**0.00% of splits positive**, IS→OOS degradation **+0.404 R**. Cost drag scales
inversely with stop width (2.0-ATR configs carry half the fee fraction of
1.0-ATR ones) — which is the one lever that survived, and it was not enough.
