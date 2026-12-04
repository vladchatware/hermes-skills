# Off-Killzone Trading — Extended Spec

## Concept

When a killzone entry is missed (price never reaches limit, move already happened),
flip to **off-killzone gap positioning** as a secondary play. Off-killzone = gaps
between institutional session windows.

**Not a hard flip.** Gap bias is context-dependent:
- **Continuation** (strong momentum, aligned TFs, current setup) — bearish/bullish
  structure intact, gap just carries drift
- **Reversal** (exhausted move at killzone close, price stretched to extreme)
- **Chop** (no edge, wait for next zone)

**Cron-based bookends.** Cron at gap open makes a call. Cron at gap close evaluates
it. No mid-gap loop. No manual toggle needed.

## One-Call-Per-Gap Methodology

### Why one call, not per-candle

G1 forward test (Jun 08, 2026) proved: 1/10 prediction accuracy despite correct
bearish thesis (-$349 drift). 5m candles in gaps are noise — range tight ($300-500),
direction flips randomly. Single-candle accuracy is a vanity metric. Net move over
full window is the real test.

### Call format

At gap open, make one unambiguous call:
- **UP** — predict close > open at gap end
- **DOWN** — predict close < open at gap end
- Include expected range: `DOWN -$200-400` or `UP +$300-500`

No hedging, no conditional, no mid-gap revision. One directional bet per gap.

### Net move tracking

- Calculate: `close_price - open_price` at gap end
- Positive = UP, Negative = DOWN
- Compare to call direction
- If net move < $100 absolute, classify as **mixed** (gap chop, no edge)

### Result categories

| Condition | Result |
|-----------|--------|
| Call direction matches net move sign, net move ≥ $100 | correct |
| Net move < $100 absolute from open | mixed |
| Call direction opposite to net move sign, net move ≥ $100 | wrong |

## Gap Characteristics

| Gap | Duration | Typical behavior |
|-----|----------|-----------------|
| G1 (11-13) | 2h | Asia low-liquidity drift, sets up London. Often slow, range-bound. |
| G2 (16-20:30) | 4.5h | Longest gap. London close → NY open. Can trend if NY continuation. |
| G3 (22-23) | 1h | Brief gap between NY AM close and NY Lunch. Fast, tight range. |
| G4 (00-00:30) | 0.5h | Shortest gap. Lunch close → NY PM. Often continuation of lunch chop. |
| G5 (03-07) | 4h | NY PM close → Asia open. Overnight drift. Widest range potential. |

## Historical Data

### G1 — Jun 08 (original per-candle approach, now superseded)

- Bias: continuation short (Asia bearish -$911)
- Price: $62,770 → $62,673 (net -$97, -0.15%)
- Low: $62,421 (range $425)
- Per-candle accuracy: 1/10 (10%)
- Thesis accuracy: correct (bearish drift, -$349 from entry to low)
- **Lesson:** Macro direction right, micro predictions wrong. Switch to one-call-per-gap.

## Operational Notes

### Temp state files (intra-day only)
Per-gap JSON at `~/.hermes/data/off-kz-G1.json` (each gap has its own file).
Only holds `active`/`enabled` flags. All directional context + results written
to operations log.

### Operations log path
`~/.hermes/memory/operations/YYYY-MM-DD.md`
Append gap open and close entries to this file for continuity. Historical runs
are read from here for aggregate reporting.

### Weekend guard implementation
```python
# Pseudo: check both timezones
utc_dow = datetime.now(timezone.utc).weekday()  # Mon=0
bkk_dow = datetime.now(timezone(timedelta(hours=7))).weekday()
if utc_dow >= 5 and bkk_dow >= 5:
    skip()  # both agree weekend
else:
    proceed()  # at least one is weekday
```

### Price fetching (no auth needed)
```bash
curl -s 'https://fapi.binance.com/fapi/v1/ticker/24hr?symbol=BTCUSDT' | \
  python3 -c "import sys,json; t=json.load(sys.stdin); print(t['lastPrice'])"
```

### Operations log path (canonical record)
`~/.hermes/memory/operations/YYYY-MM-DD.md`
Append gap calls and results to this file. This is the sole canonical record —
feeds into 3am-upkeep for daily/weekly/monthly summaries.

## Cross-References

- **shared-instructions** skill — has the Forward Test section at class level.
  Off-killzone rules live here; shared-instructions references this skill.
- **btc-session-analysis-api** — used for killzone sessions, not gaps.
  Gaps use lighter toolset (terminal+file only, no chart rendering).
