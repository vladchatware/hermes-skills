# Rolling Pre-Compute for Large Candle Datasets

O(n) incremental feature computation for 645k+ candle backtests.
Replaces O(n²) slice-based recomputation that kills the process.

## Core Pattern

Don't slice `candles[:i+1]` for each candle i — use rolling sums and
deques that add the current value and subtract the expired value.

## Feature Implementations

### Rolling VWAP (window=12)

```python
cum_pv = 0.0  # sum of avg_price * volume
cum_v = 0.0   # sum of volume
for i in range(n):
    avg_p = (candles[i]["high"] + candles[i]["low"] + candles[i]["close"]) / 3
    cum_pv += avg_p * candles[i]["volume"]
    cum_v += candles[i]["volume"]
    if i >= window:
        old = candles[i - window]
        old_avg = (old["high"] + old["low"] + old["close"]) / 3
        cum_pv -= old_avg * old["volume"]
        cum_v -= old["volume"]
    if i >= window - 1 and cum_v > 0:
        vwaps[i] = cum_pv / cum_v
```

### Rolling Volume Ratio (window=24)

```python
vol_deque = []
vol_sum = 0.0
for i in range(n):
    vol_deque.append(candles[i]["volume"])
    vol_sum += candles[i]["volume"]
    if len(vol_deque) > window:
        vol_sum -= vol_deque.pop(0)  # O(1) with deque
    if len(vol_deque) == window:
        avg_vol = vol_sum / window
        vol_ratios[i] = candles[i]["volume"] / avg_vol if avg_vol > 0 else None
```

### Rolling RSI (window=14, SMA-based)

```python
gains = [0.0] * n
losses = [0.0] * n
for i in range(1, n):
    d = candles[i]["close"] - candles[i-1]["close"]
    gains[i] = d if d > 0 else 0.0
    losses[i] = -d if d < 0 else 0.0
# Then SMA over window:
for i in range(window, n):
    avg_g = sum(gains[i - window + 1 : i + 1]) / window
    avg_l = sum(losses[i - window + 1 : i + 1]) / window
    rsis[i] = 100 - (100 / (1 + avg_g / avg_l)) if avg_l > 0 else 100
```

Note: This is SMA-RSI not Wilder's RSI. Fine for CPVC purposes.
Wilder's uses an EMA which complicates the rolling pattern.

### Rolling ATR (window=14)

```python
trs = [0.0] * n
for i in range(1, n):
    h, l, pc = candles[i]["high"], candles[i]["low"], candles[i-1]["close"]
    trs[i] = max(h - l, abs(h - pc), abs(l - pc))
for i in range(window, n):
    atrs[i] = sum(trs[i - window + 1 : i + 1]) / window
```

### Momentum (window=5)

```python
for i in range(window + 1, n):
    momentums[i] = (candles[i]["close"] - candles[i - window - 1]["close"]) / \
                   candles[i - window - 1]["close"] * 100
```

### Swing Levels (local max/min, ±20 neighborhood)

```python
lookback = 20
for i in range(1, n - 1):
    start = max(0, i - lookback)
    end = min(n, i + lookback)
    ch = candles[i]["high"]
    if all(candles[j]["high"] < ch for j in range(start, end) if j != i):
        for future in range(i, min(i + lookback, n)):
            swings_high[future].append(ch)
    cl = candles[i]["low"]
    if all(candles[j]["low"] > cl for j in range(start, end) if j != i):
        for future in range(i, min(i + lookback, n)):
            swings_low[future].append(cl)
```

This is O(n × lookback) = ~25M comparisons for 645k candles — fast enough (~2s).
Each swing is propagated forward `lookback` candles so downstream pattern
checks see it without back-referencing.

## Performance Reference

| Dataset size | O(n²) version | O(n) version |
|-------------|---------------|-------------|
| 120k candles | Never finished (kill) | 2s |
| 645k candles | Never finished (kill) | 11s |

## Anti-pattern

```python
# DON'T — O(n²) per candle
for i in range(n):
    window = candles[:i+1]  # Python copies i+1 elements each iteration!
    vw = compute_vwap(window, 12)   # loops over window again
    rs = compute_rsi(window, 14)    # loops over window again
    vr = compute_volume_ratio(window, 24) # loops over window again
```

645k iterations × average 300k copies = ~100B element copies before
any actual math. This is the single most destructive performance bug
in candle-processing code.
