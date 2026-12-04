# Gap Character Taxonomy

Each off-killzone gap has a unique edge character defined by its liquidity window, 
catalyst timing, preceding session, and empirical track record. The close autopsy 
MUST evaluate against these gap-specific criteria — not generic "was direction right."

## G1 — Asia→London (11:00-13:00 BKK, 2h)

| Property | Value |
|----------|-------|
| Duration | 2h |
| Preceding session | Asia close (10:00) |
| Following session | London open (12:00) |
| Catalyst | None (London open at 13:00 = gap already closing) |
| Liquidity | Thin chop between Asia close and London open |
| Typical drift | Range-bound, $300-500 max |
| Edge type | Asia drift continuation OR London open reversal |
| Edge verification | Currently NO edge (0/1 wins, -$140 net) |
| Conviction cap | LOW-MEDIUM max |
| Close questions | Did Asia close direction carry? Did London open reverse? Was drift clean or chop? |

**Empirical note:** G1's 2h window with no catalyst makes it the weakest gap for 
directional calls. Chop dominates. Calls should default [SILENT] unless exceptional 
level alignment exists. The London open at 12:00 (inside the gap window) CAN drive 
a reversal, but timing it from the gap open at 11:00 is difficult.

## G2 — London→US Morning (16:00-20:30 BKK, 4.5h)

| Property | Value |
|----------|-------|
| Duration | 4.5h (longest gap) |
| Preceding session | London close (15:00) |
| Following session | US Morning open (20:30) |
| Catalyst | US open data/events at 20:30 |
| Liquidity | Thin in Phase 1 (16:00-19:00), catalyst-driven in Phase 2 (20:30) |
| Typical drift | Biphasic — drift first half, possible reversal on US open |
| Edge type | Two-phase (drift → catalyst flip) |
| Edge verification | Currently NO edge (0/2 wins, -$152 net) |
| Conviction cap | MEDIUM max (drops to LOW after 19:00 when US open reversal risk rises) |
| Close questions | Which phase dominated? Phase 1 drift match call? Phase 2 US open change flow? Call aligned with correct phase? |

**Two-phase analysis:**
- Phase 1 (16:00-19:00): London close drift. If London was trending, drift tends to 
  continue in thin books. If London was choppy, Phase 1 is noise.
- Phase 2 (19:00-20:30): Positioning for US open. Reversals common here as 
  institutional flow prepares for the next killzone.
- The call's success depends on WHICH phase the LLM was trading. A bearish call 
  that works in Phase 1 but gets reversed by US open at 20:30 is still directionally 
  wrong on total net move — but the reasoning was sound for Phase 1.

## G3 — US Morning→US Lunch (22:00-23:00 BKK, 1h)

| Property | Value |
|----------|-------|
| Duration | 1h (shortest non-micro gap) |
| Preceding session | US Morning close (21:45) |
| Following session | US Lunch open (23:00) |
| Catalyst | None (pure continuation window) |
| Liquidity | Moderate — US Morning liquidity carries over briefly |
| Typical drift | Continuation of US Morning direction, $200-500 range |
| Edge type | Pure continuation of US Morning momentum |
| Edge verification | **Edge confirmed** (2/3 wins, +$1,464 net, best Sharpe) |
| Conviction cap | HIGH (only gap with proven edge) |
| Close questions | Did US AM momentum carry through? Exhaustion signals? Call aligned with continuation or fighting momentum? |
| Fade trigger | ONLY consider fade if US AM trended $500+ AND clear exhaustion (volume <100 BTC on 15M in last 45min, long upper wicks, failed breaks) |

**Empirical note:** G3 is the ONLY gap with demonstrated positive edge. The 
reason is structural: US Morning (20:30-21:45) is a high-volume institutional 
session that often trends directionally. The 1h gap before US Lunch inherits 
that momentum. Fading requires specific exhaustion signals — default to 
continuation unless proven otherwise.

## G4 — US Lunch→US Evening (00:00-00:30 BKK, 30min)

| Property | Value |
|----------|-------|
| Duration | 30min (micro-gap) |
| Preceding session | US Lunch close (00:00) |
| Following session | US Evening open (00:30) |
| Catalyst | None |
| Liquidity | Thinnest window. 15M candles at 42-85 BTC typical |
| Typical drift | Hard-capped at ~$80 in 30min |
| Edge type | TF alignment gate (3+ TFs aligned → call, else [SILENT]) |
| Edge verification | Currently NO edge (0/2 wins, -$75 net, 1 scratch) |
| Conviction cap | LOW max (or [SILENT]) |
| Close questions | Was drift within ~$80 capacity? Was target wedged to drift or anchored to distant levels? Did setup fire in first 10min? |
| Timing rule | Setup must fire in first 10min of the gap. 30min is too short to wait for a turn. |

**Drift capacity rule:** The ~$80 hard cap means any target beyond a few basis 
points is unreachable from most entry prices. Wedge targets to drift capacity, not 
to distant structural FVG zones. If the nearest target level is >$100 away, the 
call will almost certainly miss on magnitude even if direction is correct.

**Topping process mismatch:** A topping/bottoming process takes 2-6 hours (multiple 
gap windows). G4 cannot capture a process that hasn't started. Don't call a 
reversal in G4 because "it's due" — the setup must be firing right now.

## G5 — US Evening→Asia (03:00-07:00 BKK, 4h)

| Property | Value |
|----------|-------|
| Duration | 4h (tied for longest with G2) |
| Preceding session | US Evening close (03:00) |
| Following session | Asia open (07:00) |
| Catalyst | Overnight global events possible (news, liquidations, data) |
| Liquidity | Thinnest multi-hour window. Overnight = lowest volume |
| Typical drift | US PM direction carries unless catalyst interrupts, $500-1500 range possible |
| Edge type | US PM closing direction → overnight drift |
| Edge verification | Currently NO edge (0/1 wins, -$238 net) |
| Conviction cap | MEDIUM-HIGH for same-direction drift, LOW for reversal |
| Close questions | Did US PM direction sustain? Global catalyst interrupt drift? Weekend proximity risk? |
| Weekend risk | Friday G5 is the weekend gate — asymmetric gap risk. Weekend guard: check BOTH BKK+UTC. |

**Weekend proximity:** On Friday, G5 closes at 07:00 BKK and the next gap doesn't 
open until Monday 11:00 (G1). The ~52h weekend gap means any call on Friday G5 
carries asymmetric weekend gap risk. Calls on Friday should be [SILENT] unless 
the setup is exceptionally clear, and weekend proximity must be flagged in the 
close autopsy.

**Catalyst interruption:** Overnight gaps are vulnerable to global catalyst events 
(Asia news, liquidation cascades, geopolitical headlines) that can interrupt drift 
in ways intraday gaps aren't. Always check if a catalyst changed the gap's flow 
before attributing the result to structural factors.

## Common Close Assessment (all gaps)

Every gap close MUST evaluate these regardless of gap-specific factors:

1. **Liquidity assessment:** Compare 15M candle volumes to the preceding killzone's 
   averages. If significantly lower (<50% of killzone avg), liquidity was the 
   primary driver. Note whether thin book amplified or constrained the move.
2. **Preceding session carryover:** Did the prior killzone's momentum carry through 
   the gap? Was the call aligned with that direction or fighting it?
3. **Verdict synthesis:** One line capturing this gap's specific failure or success 
   mode — not "direction right/magnitude wrong" broadly, but "G2 Phase 1 drift 
   correct but US open reversed it" or "G4 target $130 below entry — unreachable 
   from 30min capacity."
4. **Sample size warning:** Always report N alongside hit rate. Default: "N<10 — 
   sample too small for conclusion" unless stated otherwise.

## Key Differences from Killzone Analysis

| Dimension | Killzone | Off-killzone gap |
|-----------|----------|-----------------|
| Entry | Structural (FVG, swing, limit) | Directional call only |
| SL/TP | Required | None (gaps are paper) |
| TF analysis | 1W→4H→1H→15M top-down | Gap-specific (see per-gap above) |
| Volume/liquidity | Normal | Thin — drives the edge |
| Edge | Structural level holds/rejects | Low-liquidity drift/continuation |
| Conviction | 70%+ to trade | Gap caps conviction (G4 max medium) |
| Track record | PnL on real positions | Net move + hit rate in ops log |
| Close autopsy | Position reconciliation, TF trend shift, lesson | Gap-specific character eval + liquidity assessment |
