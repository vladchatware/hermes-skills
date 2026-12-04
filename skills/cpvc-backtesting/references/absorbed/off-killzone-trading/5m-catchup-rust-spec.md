# 5m Catchup — Rust Implementation (v2)

Updated June 10, 2026 — after 4 detector iterations.

## The Edge (final)

> Know where price has no reason to be. Watch it drift there.

**Counter-trend 5m candle in bearish macro during gap → SHORT.**
Detection is candle-by-candle, not level-based. The drift itself
is the signal.

## Detector

Located in `src/detector.rs`. Signature:
```rust
pub fn detect(price: f64, prev_close: f64, gap_open_price: f64,
              gap_high: Option<f64>, zone: &MacroZone) -> Option<DriftCall>
```

Triggers when:
- **Bearish macro** (W+4H agree) + **5m close > prev_close** (candle went up)
  → counter-trend drift → SHORT
- **Bullish macro** + **5m close < prev_close** (candle went down)
  → counter-trend drift → LONG

Confidence: W+4H agree = high, partial = medium. Not based on move size.

Target: gap_high * 0.997 (revert below the prior peak).

See `references/detector-evolution.md` for the 4 failed iterations
that led here.

## State Tracking

Per-gap state in `off-kz-G[1-5].json`:
- `gap_high` — running high (updated each tick if price > prior)
- `gap_low` — running low (updated each tick if price < prior)
- `prev_close` — previous 5m close for momentum comparison

These are tracked in `state.rs`:
- `track_gap_extremes()` — updates high/low
- `set_prev_close()` / `get_prev_close()` — momentum tracking

## Architecture

```
Binance WS → klines in SQLite (5m, 15m, 1h, 4h)
     ↓
Per 5m candle close:
  1. Check if in active gap (G1-G5, BKK time, weekday filter)
  2. Build macro zone (W+4H trend)
  3. Track gap high/low/prev_close
  4. Run detector
  5. Write state file + log call
     ↓
Launchd daemon (com.hermes.5m-catchup)
```

## Management

Build: `cd ~/.hermes/bin/5m-catchup && cargo build --release`
Restart: `launchctl kickstart gui/$(id -u)/com.hermes.5m-catchup`
Logs: `~/.hermes/logs/5m-catchup.log`, `~/.hermes/logs/5m-catchup.error.log`
DB: `~/.hermes/data/5m-catchup.db`
State: `~/.hermes/data/off-kz-G[1-5].json`

## Forward Test PWA

State files consumed by `relay/forwardTestWatcher.ts` → WebSocket → PWA chart.
See `references/forward-test-pwa.md`.
