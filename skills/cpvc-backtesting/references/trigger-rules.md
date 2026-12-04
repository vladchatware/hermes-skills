# Trigger Rules Reference — CPVC Backtesting

## Architecture overview

Three-layer filter system. Only calls that pass all three layers execute.

```
LAYER 1: Structural trigger (mechanical script)
  └─ Must fire one of:
       ├─ Price at 4H bearish FVG top (short) / bullish FVG bottom (long)
       ├─ Price at 4H swing high (short) / 4H swing low (long)
       └─ Price at M15 swing high + M15 not uptrend (short) / M15 swing low + M15 uptrend (long)

LAYER 2: Macro alignment (mechanical script)
  └─ Short: W downtrend OR 4H downtrend
  └─ Long: W uptrend OR 4H uptrend

LAYER 3: Agent review (LLM)
  └─ Geopolitical override → block all if active crisis
  └─ News/catalyst check → block if event within 2h
  └─ Structural context not in data (killzone flip, bottoming process, volume profile)
  └─ Dead zone check → skip if between FVG boundaries with no catalyst
```

Booster conditions (gap session, liquidity drop, dual macro alignment) modify conviction but are NOT gates. They add agent-interpreted confidence levels.

## Parameter tuning history

### Run 1 — Original looser rules (per-session analysis, not from CPVC script)

340 calls in 4 days (85/day). 56.5% WR. Too much volume — every swing high/low that vaguely aligned with macro fired a call. The user correctly called it 50/50 noise.

**Trigger conditions:** near_swing_high (0.3%), m15_lower_highs, in_bearish_fvg, m15_exhaustion — fired independently.

### Run 2 — Tight gates (gap session + liquidity drop 30% as hard requirements)

5 calls in 4 days (1.25/day). 80% WR. Quality high but unusably low volume. Fold distribution collapsed — most folds had 0 calls. The gates were too restrictive (70% liquidity drop threshold killed almost all mid-range volume environments).

**Key insight:** Hard gates are the wrong model. Liquidity regime and time window are context signals, not binary pass/fail.

### Run 3 — Boosters instead of gates, wider structural triggers

223 calls in 4 days (56/day). 57.4% WR (61.2% shorts, 55.1% longs). Shorts outperform in bearish data period. Fold_2 correctly 0 calls (bounce regime with no short setups).

**Changes from Run 2:**
- Liquidity drop: 0.85 (15%) instead of 0.7 (30%)
- 4H FVG lookback: 48 candles instead of 12 (catches older but still relevant FVGs)
- M15 swing proximity: 0.4% (tighter than original 0.5% but not a gate)
- Conviction scoring: sum of 4 boosters (gap + liq_drop + W_trend + H4_trend)
- Added M15 swing-high + bearish/range M15 as a separate short signal
- Added in_bearish_fvg on 1H and M15 as well as 4H

**CPVC result:** Running CPVC on this configuration is the first valid test. The conviction inversion finding (medium outperforms high) emerged from this run.

## Key parameters (current, Run 3)

```python
LIQUIDITY_DROP_THRESHOLD = 0.85     # 15% drop from 20-candle average
H4_FVG_LOOKBACK = 48                # 8 days of 4h candles
M15_PROXIMITY = 0.004               # 0.4% from swing high/low
SL_ATR_MULT = 1.5                   # Stop loss in ATR multiples
TP_ATR_MULT = 2.5                   # Take profit in ATR multiples
TREND_WINDOW = 24                   # 24 candles (5m) for trend → 2h window
VWAP_WINDOW = 12                    # 12 candles (5m) → 1h
MIN_HIT_CANDLES = 4                 # Look ahead 4 candles per call
```

## Gap session definition

```python
def is_gap_session(hour_utc):
    # Asia killzone: 00-04 UTC → skip
    # London killzone: 05-08 UTC → skip
    # NY killzone: 13-20 UTC → skip  
    # All other hours are off-killzone gaps
```

Used as booster only, not gate. In a bearish macro, shorts in gap sessions (low liquidity continuation) performed better than shorts in killzones (high liquidity trend following).
