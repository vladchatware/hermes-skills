# Catalyst Filter for 5m Catchup

The drift edge only exists when the market has NO reason to move.

## Rule

Before detecting drift, the 5m catchup binary checks `catalyst::has_catalyst()` in `src/catalyst.rs`. If a scheduled catalyst window is active → [SILENT] on all gaps.

## Current Schedule (UTC)

| Event | Date | Window (UTC) |
|-------|------|-------------|
| CPI | 2026-06-10 | 12:30-15:30 |
| FOMC | 2026-06-17 | 17:30-20:00 |
| NFP | 2026-07-03 | 12:30-15:30 |

## Separation of Concerns

- **Killzone sessions** — trade during catalysts; real momentum, structural levels, limit entries only
- **5m catchup gaps** — [SILENT] during catalysts; the edge is "no reason to be there," not "catalyst-driven momentum"
- **Off-killzone gap trading** (cron jobs) — should also check for catalysts before calling

## CPI June 10, 2026 Lesson

G2 (16:00-20:30 BKK) overlapped CPI (19:30 BKK / 12:30 UTC). Binary fired drift calls during CPI — price had real momentum from the inflation print:
- 4h bullish FVG reclaimed
- 3 consecutive 1h bullish candles
- SL hit on killzone short entry

Without the filter, the gap detector called SHORT on the counter-trend drift — structurally correct read, but the catalyst invalidated the fade thesis. Price had a reason to move.

## Adding New Catalysts

Edit `~/.hermes/bin/5m-catchup/src/catalyst.rs` → `CATALYST_SCHEDULE` array:

```rust
const CATALYST_SCHEDULE: &[(&str, &str)] = &[
    ("YYYY-MM-DD", "HH:MM-HH:MM"),
];
```

Rebuild and restart:
```bash
cd ~/.hermes/bin/5m-catchup && cargo build --release
launchctl kickstart gui/$(id -u)/com.hermes.5m-catchup
```
