# 5m Catchup Detector — Evolution (June 10, 2026)

Four iterations in one session. Each corrected a wrong assumption.

## Iteration 1: Drift from gap_open (wrong)

```
Detect: price drifted >0.25% from gap_open against macro → call
```

**Why wrong:** Threshold too rigid. A +0.06% sustained counter-trend drift
IS the edge, but 0.25% filter blocks it. gap_open is arbitrary — the edge
isn't "moved X% from some point," it's "moving against the trend at all."

**User signal:** "why not short 5m longs since on the major resistance?"

## Iteration 2: 5m candle + resistance fade (wrong)

```
Detect: bearish macro + 5m bullish + price near resistance → SHORT
```

**Why wrong:** The resistance check used structure engine swing levels,
all from May ($75K-$82K) — irrelevant to current $61K price. `extract_swings()`
keeps top 5 by magnitude so post-regime-shift all levels are stale.

**User signal:** "that's not the user edge, look it up again"

## Iteration 3: Price breached resistance (wrong)

```
Detect: bearish macro + price ≥ resistance level → SHORT
```

**Why wrong:** Same stale-level problem. Removed 5m candle direction entirely
but the edge IS candle price action. "Price that drifted was long."

**User signal:** "Yeah, you are nailing it, but it was based on candle price
action, no? how is it irrelevant now?"

## Iteration 4: Running gap extremes + 5m candle (correct)

```
Detect: bearish macro + 5m close > prev_close (candle went up)
         + running gap high tracking for confidence
```

**How it works:**
- Track `gap_high`, `gap_low`, `prev_close` per gap in state file
- Every 5m tick: compare current close to previous close
- Macro bearish + 5m went up → counter-trend drift → SHORT
- Macro bearish + 5m went down → trend-following → [SILENT]
- Confidence: W+4H agree = high, partial = medium
- Target: prior gap_high × 0.997

**Key insight:** The edge is structural DISCREPANCY, not move magnitude.
A +0.08% 5m up in bearish macro IS high-confidence.

## Confidence scaling (corrected)

| What | Wrong | Right |
|------|-------|-------|
| Basis | Move size | Thesis strength |
| High | Big jump + new gap high | W+4H agree + 5m counter-trend |
| Medium | Medium jump | Partial macro agreement |
| Low | Small jump | N/A — edge is structural |

## New state file fields

- `gap_high` — running high during gap
- `gap_low` — running low during gap
- `prev_close` — previous 5m close (momentum comparison)

## Pitfalls

- **Structure engine swings stale after regime shift.** Use running gap
  extremes only, never pre-calculated swing/FVG levels.
- **Don't gate detection on move size.** The edge is discrepancy.
- **Track prev_close per-tick.** First tick has no prev_close → fallback
  to gap_open.
- **Catalyst filter.** Detector is only valid in dead sessions. During CPI,
  FOMC, NFP → [SILENT]. See `references/catalyst-filter.md`.
- **Killzone vs gap separation.** Killzone sessions trade catalysts with
  structural levels. 5m catchup only runs on gaps — never fire drift calls
  during catalyst windows. The killzone US Morning CPI loss (June 10) was
  a market entry on continuation through a catalyst; the detector would have
  also been wrong if unfiltered.
