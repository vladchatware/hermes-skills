# Account-wide history & lifetime PnL (SAPI)

Use when a user asks "all time" / "how much have I made or lost on Binance" — futures
income alone is NOT account-wide and gives wrong answers.

## Silently window-capped endpoints — ALWAYS chunk

- `/sapi/v1/capital/deposit/hisrec` and `/sapi/v1/capital/withdraw/history`:
  a pull without (or with partial) time params returns only the recent ~3 months,
  with NO error or hint. Verified Sep 2026: unbounded pull → 5 deposits; chunked
  sweep → 46 deposits + 61 withdrawals back to 2021. First deposit was 2021, older
  windows (2017+) simply return empty.
- Recipe: explicit `startTime`/`endTime` in **≤80-day windows** (verified working),
  `limit=1000`, dedupe by `id`, sleep ≥0.2s between calls or you collect 429s.
- `/sapi/v1/accountSnapshot`: `-5026 "Start time query records range is too long"`
  unless the window is short; retention is limited anyway (2024 probes returned
  nothing). Note response key is `snapshotVos` with lowercase 'os'.
- `/sapi/v1/asset/transfer`: `type` is MANDATORY (1=main→umfut, etc.) — omitting it
  gives `-1102 Mandatory parameter 'type'`. Paginated via `current`/`size`, `total`
  tells page count.
- `/sapi/v1/asset/get-funding-asset`: POST only — GET returns
  `-1000 Request method 'GET' is not supported`.

## Timestamp traps

- `hisrec.insertTime` = ms epoch **int**; `withdraw.applyTime` = **string**
  `"YYYY-MM-DD HH:MM:SS"`. Normalizing one with `mktime` (seconds) while the other
  is ms buckets all string-dated rows to 1970. Normalize both to ms first, then sort.

## Lifetime PnL identity (account-wide)

When fiat orders (`/sapi/v1/fiat/orders`, `transactionType` 0/1, yearly chunks),
P2P (`/sapi/v1/c2c/orderMatch/listUserOrderHistory`), and Pay
(`/sapi/v1/pay/transactions`) are all empty, all external flow is on-chain and:

```
lifetime PnL = value_now(spot + UM futures + COIN-M + funding + earn)
             − Σ deposits(USD @ tx-date) + Σ withdrawals(USD @ tx-date, net of fees)
```

- Value coin flows via public `/api/v3/klines` 1d close at tx date (±3-day fallback
  for delisted coins; cache per coin+day, ~0.12s sleep).
- Cross-check the futures-era subset against `/fapi/v1/income` (see main SKILL.md).
- Report settled vs unsettled separately (`crossUnPnl`).

## Common misread (cost a user-visible correction, Sep 2026)

"Total losses for all years" answered from `/fapi/v1/income` alone reported −$88.77;
the account-wide identity gave **+$1,253.84** — the spot era (2021→2026) had been
profitable and futures (2026-05→) only a recent slice. Split the answer by era:
on-chain flows per year (in/out USD), spot-era net vs futures-era net.

## Working scripts on this machine

- `~/.hermes/scripts/binance_lifetime_flows.py` — chunked sweep 2017→now, fiat/P2P/Pay
  check, balance snapshot, saves `~/.hermes/data/futures/account_flows.json`
- `~/.hermes/scripts/binance_value_flows.py` — re-values saved flows at tx-date close,
  writes `account_flows_valued.jsonl`, prints per-year table + PnL identity
- `~/.hermes/scripts/binance_income_alltime.py` — futures `/fapi/v1/income` full dump
  (resumable jsonl) with per-year realized/comm/funding table
