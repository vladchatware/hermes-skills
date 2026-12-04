# Forward Test PWA Integration

Two parallel pipelines pipe off-killzone trade data to the Flappy PWA.

## Pipeline 1: forwardTestWatcher (real-time WS events)

The older pipeline — `forwardTestWatcher.ts` polls state files every 3s and broadcasts live entry/update/exit events.

```
5m-catchup binary (Rust)
  → writes off-kz-G[1-5].json state files
  → relay/forwardTestWatcher.ts polls every 3s
  → broadcasts {type: 'forward_test_entry/update/exit'} on /klines WS
  → PWA useForwardTestStream hook receives (strategyLabel: 'HL')
  → Chart component renders entry/exit markers
```

## Pipeline 2: relay off-kz cache (snapshot + REST)

The newer pipeline — `unified.ts` reads all gap files synchronously at startup + every 60s, serves via REST endpoint and WS snapshot.

```
Cron jobs write ~/.hermes/data/off-kz-G*.json (entry + close fields)
  → relay/loadOffKZTradesSync() reads every 60s
  → memory cache (offKzCache: OffKZTrade[])
  → REST: GET /offkz/trades returns full list
  → WS: { type: 'offkz_snapshot', trades: [...] } on new /klines connect
  → PWA useOffKZStream hook receives (strategyLabel: 'G1'–'G5')
  → TradeHistory shows gap-labeled trades alongside KZ/HL entries
```

## Comparison

| Aspect | Pipeline 1 (forwardTestWatcher) | Pipeline 2 (relay cache) |
|--------|-------------------------------|--------------------------|
| Update frequency | Every 3s (near real-time) | Every 60s (batch refresh) |
| Message type | `forward_test_entry/exit` | `offkz_snapshot/update` |
| PWA hook | `useForwardTestStream` | `useOffKZStream` |
| Label in TradeHistory | `HL` | `G1`–`G5` |
| Historical data | On connect via `forward_test_snapshot` | On connect via `offkz_snapshot` + REST poll |
| Real-time POST | Not available | `POST /offkz/trade` triggers refresh + WS broadcast |

## Key Files

- `~/.hermes/bin/5m-catchup/src/state.rs` — GapState struct (gap_high, gap_low, prev_close, gap_open_price)
- `~/Projects/flappy-pwa/relay/forwardTestWatcher.ts` — State file poller + WS broadcaster
- `~/Projects/flappy-pwa/relay/unified.ts` — Imports watcher, serves `/forward-test` HTTP debug
- `~/Projects/flappy-pwa/src/hooks/useForwardTestStream.ts` — PWA hook, handles snapshot + live events
- `~/Projects/flappy-pwa/src/App.tsx` — Merges forwardTestTrades into Chart + TradeHistory

## Message Types (on /klines WebSocket)

| Type | When | Fields |
|------|------|--------|
| `forward_test_entry` | New drift call | `{trade: {gap, bias, price, sl, tp, confidence}}` |
| `forward_test_update` | PnL update | `{trade: {gap, pnl}}` |
| `forward_test_exit` | Call closed or replaced | `{trade: {gap, pnl, status}}` |
| `forward_test_snapshot` | On WS connect | `{trades: [...]}` — historical completed |

## Entry Replacement Lifecycle

When gap fires new call while previous still active:

1. Old position → `forward_test_exit` with PnL
2. New position → `forward_test_entry`
3. Both appear as separate records in PWA

**Before fix:** `positions.set(gap, trade)` silently overwrote — no exit, no PnL.

## Common Bugs

1. **No markers** — SW cache. Hard refresh.
2. **Same-candle skip** — `entryTs === exitTs`. Ensure timestamps differ ≥5min.
3. **Timestamp units** — All ms. Candle `time` from Binance `k.t` is ms.
4. **Scoped variable** — `forwardTestPositions` inside closure, need getter export.
5. **Missing snapshot** — Verify state files have `active: false` + `result`.

## HTTP Debug

```bash
curl -s http://localhost:8443/forward-test | python3 -m json.tool
```

## Restart

```bash
cd ~/Projects/flappy-pwa && bun run build
pkill -f "bun.*unified"
bun run relay/unified.ts &
```
