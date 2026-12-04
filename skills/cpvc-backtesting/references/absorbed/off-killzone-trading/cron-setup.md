# Gap Bookend Cron Setup

Each off-killzone gap uses TWO cron jobs: one open (fires at gap start), one
close (fires at gap end). No mid-gap agent loop.

## Gap Schedule (BKK = UTC+7)

| Gap | Window | Open cron | Close cron | Weekdays |
|-----|--------|-----------|------------|----------|
| G1 | 11:00-13:00 | `0 11 * * 2-5` | `0 13 * * 2-5` | Tue-Fri |
| G2 | 16:00-20:30 | `0 16 * * 1-5` | `30 20 * * 1-5` | Mon-Fri |
| G3 | 22:00-23:00 | `0 22 * * 1-5` | `0 23 * * 1-5` | Mon-Fri |
| G4 | 00:00-00:30 | `0 0 * * 2-6` | `30 0 * * 2-6` | Tue-Sat |
| G5 | 03:00-07:00 | `0 3 * * 2-5` | `0 7 * * 2-5` | Tue-Fri |

## Prompt Structure (v2 — Drift-based)

The edge is NOT predicting direction. The edge is identifying an unsustainable
price level and watching low-liquidity expose it. No forced calls.

### Open prompt

1. Read per-gap state file. If `enabled=false` → [SILENT]. If `active=true` → report existing note & [SILENT].
2. Weekend guard: check BOTH BKK+UTC day-of-week. [SILENT] if both weekend.
3. Get current BTCUSDT price (curl free, no auth).
4. Identify: is price at an unsustainable level given higher-TF structure?
   - Higher TFs (W+4H) must clearly agree on direction
   - Price at resistance/support that contradicts that direction (e.g., bearish W+4H but price sitting at resistance after thin-volume bounce)
   - No catalyst imminent that could flip the structure (check macro calendar)
5. If a clear unsustainable level exists:
   - Write per-gap state file: `active=true`, `note` describing the level + macro context
   - Output ONE line to user: what level looks unsustainable + why it won't hold
6. If no clear unsustainable level → [SILENT]. No forced calls.

### Close prompt

1. Read per-gap state file. If `active=false` or `call=null` → [SILENT].
2. Get current BTC price.
3. Did the unsustainable level resolve? Did price drift toward the macro-aligned direction?
4. If noteworthy drift happened → one-liner to user: what resolved + how much.
5. If nothing noteworthy → [SILENT].
6. **Update per-gap state: READ existing file, APPEND new run to `runs` array with date, entry, exit, result, net_move. PRESERVE all existing fields. Set `active=false`. WRITE back.**
   - CRITICAL: A simple `write active=false, net_move=X` overwrites the whole file and drops the accumulated `runs` array — weeks of data silently lost.

### No more:
- Directional calls at gap open (UP/DOWN with entry/SL/TP)
- Table-formatted reports
- Tight SL for gap chop
- Forced entries when no edge

## Weekend guard

Check both BKK and UTC day-of-week. Only block when both are Saturday/Sunday.
If either is a weekday, gap is valid.

G4 fires at 00:00 BKK = 17:00 UTC previous day. BKK Tuesday, UTC Monday — both
weekdays, valid. The cron schedules already account for this (Tue-Sat schedule).

## Required Skills

Every gap cron job MUST have these skills in its `skills` array:
- `caveman` — ensures delivery uses compressed style
- `shared-instructions` — ensures operating conventions (channel discipline, etc.)

## State files

### Per-gap state files

`~/.hermes/data/off-kz-G2.json` (example — each gap has its own file):

```json
{
  "enabled": true,
  "active": false,
  "call": "drift setup observed: price at $63,200 after thin-volume bounce, 4H bear FVG overhead. No catalyst to sustain.",
  "entry_price": 63200,
  "result": null,
  "net_move": null,
  "note": ""
}
```

- `active: true` → gap is currently watching drift (setup identified, awaiting close)
- `call` → description of the unsustainable level, not a directional prediction
- `result: "drift_played_out" / "drift_didnt_materialize" / "mixed"`
- `net_move: +/-$amount` — open-to-close price change

### Per-gap isolation (anti-race)

Each gap open/close pair owns its dedicated file. No gap job writes to another
gap's file. No two gap jobs fire at the same minute (schedules are staggered).

## Cron Job List (as of Jun 09, 2026)

| Job | ID |
|-----|-----|
| G2 open | d7d3c955cbaa |
| G2 close | d404f61858f2 |
| G3 open | 70eef6f0eff9 |
| G3 close | 71dfa6c5e011 |
| G4 open | e985b07dd66b |
| G4 close | 784679147bc1 |
| G5 open | 3a0c6bf5e0c5 |
| G5 close | ea33798e3ed2 |
| G1 open | fa9d443f4957 |
| G1 close | f794e15256e0 |

To find current IDs: `cronjob(action='list')` and look for off-kz-* names.

## Pitfalls

**Cron env isolation.** Cron jobs don't source `.env` by default. If the
pipe needs env vars, include auto-source fallback in the job logic.

**Per-gap files prevent state races.** Do NOT use a single shared state file
for all gaps. Per-gap files isolate each open/close pair.

**Gap chop is the norm.** Most gaps will [SILENT] because no clear unsustainable
level exists. That's correct behavior — not a failure. Better silent than wrong.

**G4 (30min) needs the tightest setup.** Only call if the unsustainable level
is within ~30min of gap open. Most G4 gaps will [SILENT].

**G2 (4.5h) is the best window.** Long enough for drift to play out. Highest
probability of a clear unsustainable level emerging from London killzone.
