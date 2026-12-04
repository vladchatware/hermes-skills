# Batch Scorer — Record-Replay CPVC (Jun 18)

Optimizes CPVC from O(N × 24 × C) to O(N + C) where
N = number of config variants, C = number of candles.

## Problem

Standard CPVC runs the full candle loop for each of 24 SL/TP combos.
For 4,567 configs: 4,567 × 24 candle loops = 109,608 loops × 646K candles.
At ~52s per pattern: 66 hours.

## Solution

**Phase 1:** Run the pattern check ONCE against all candles, recording every
Entry event with its timestamp, direction, price, and market regime at entry.
This is the same candle loop as standard CPVC, just without SL/TP scoring.

**Phase 2:** For each strategy config referencing this base pattern:
1. Filter entries by direction, regime, session, day-of-week
2. For each filtered entry, simulate SL/TP exit using config's sl_pct, tp_pct
3. Compute Sharpe, WR, calls across all simulated trades
4. INSERT result to cpvc_results.db

## Key Data Structures

```rust
struct RecordedEntry {
    entry: Entry,      // pattern, direction, entry_price, timestamp
    idx: usize,        // candle index (for evaluate_outcome)
    regime: String,    // bullish/bearish/ranging/high_vol
}

struct StrategyConfig {
    id: String,
    direction: String,       // long/short/both
    regime_filter: String,   // all/RUP/RDN/RRG or comma-sep
    session_filter: String,  // asia/london/ny or comma-sep
    day_filter: String,      // 0,1,2,3,4 or comma-sep
    sl_pct: f64,
    tp_pct: f64,
    source_pattern: String,  // base pattern name
}
```

## Filter Mapping

| Entry regime | DB regime_filter label |
|-------------|----------------------|
| bullish | RUP |
| bearish | RDN |
| ranging | RRG |
| high_vol | RUP |

Session is derived from timestamp (BKK timezone):
- asia: 07:00-16:00 BKK
- london: 15:00-05:00 BKK
- ny: 20:00-05:00 BKK

Day-of-week from timestamp: Mon=0..Fri=4. Sat/Sun always filtered out.

## CLI

```bash
# Single pattern
cd ~/.hermes/5m-catchup && cargo run --release --bin cpvc-worker -- --batch climax

# All patterns (recommended)
cd ~/.hermes/5m-catchup && cargo run --release --bin cpvc-worker -- --batch-all
```

The `--release` flag is important for speed — debug mode is 10x slower
for the 646K candle loop.

## Output

Each config variant gets its own row in cpvc_results.db with:
- `pattern_name = config.id` (e.g. `climax_asia_sl15`)
- `params_json = '{"batch":1}'` to distinguish from standard CPVC runs
- Standard fields: sharpe, wr_pct, calls, outcome, sl_pct, tp_pct, regime_restricted

## Expected Performance

| Step | Time |
|------|------|
| Load 646K candles | ~15s |
| Record entries (per pattern) | ~1-10s (varies by pattern) |
| Score 46 configs (e.g. climax) | ~0.7s |
| All 140 base patterns | ~12 min |
| vs Standard CPVC for same 4,567 configs | ~66h |
