# 5m-Catchup — Historical Backfill at Startup

## Problem

The `5m-catchup` Rust daemon starts with an empty SQLite DB. MACRO analysis
(`W:? 4h:? 1h:range`) shows `?` for weekly and 4h trends until enough WS
candles accumulate — hours or days.

## Solution

Fetch historical klines from Binance SPOT REST API at startup, before the
WebSocket connects. INSERT OR IGNORE keeps existing data from prior runs.

## Implementation

```rust
async fn backfill_history(pool: &Pool<Sqlite>) -> Result<()> {
    let client = reqwest::Client::builder()
        .user_agent("5m-catchup/0.1")
        .timeout(Duration::from_secs(30))
        .build()?;

    let timeframes = [
        ("1w", 10),    // 10 weeks
        ("4h", 168),   // 28 days
        ("1h", 168),   // 7 days
        ("15m", 672),  // 7 days
        ("5m", 1000),  // ~3.5 days (max 1000 per Binance API)
    ];

    for &(interval, limit) in &timeframes {
        let url = format!(
            "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval={}&limit={}",
            interval, limit
        );
        let resp = client.get(&url).send().await?;
        let data: Vec<Vec<serde_json::Value>> = resp.json().await?;

        for row in &data {
            let kline = Kline {
                timeframe: interval.to_string(),
                open_time: row[0].as_i64().unwrap_or(0),
                open: row[1].as_str().and_then(|s| s.parse().ok()).unwrap_or(0.0),
                high: row[2].as_str().and_then(|s| s.parse().ok()).unwrap_or(0.0),
                low: row[3].as_str().and_then(|s| s.parse().ok()).unwrap_or(0.0),
                close: row[4].as_str().and_then(|s| s.parse().ok()).unwrap_or(0.0),
                volume: row[5].as_str().and_then(|s| s.parse().ok()).unwrap_or(0.0),
                close_time: row[6].as_i64().unwrap_or(0),
            };
            // INSERT OR IGNORE to coexist with WS inserts
        }
    }
}
```

## Key details

- **SPOT API** (`api.binance.com`) has `1w` interval; Futures (`fapi.binance.com`) may not. Price is same either way for BTCUSDT.
- **Max 1000 candles** per request (Binance limit).
- **reqwest + rustls-tls** avoids openssl dependency — pure Rust TLS.
- Times out at 30s total. On failure, log warning and continue to WS.
- 5 backfill requests take ~2-5s total.

## Effect on MACRO analysis

Before backfill: `W:? 4h:? 1h:range`
After backfill (first tick): `W:downtrend 4h:uptrend 1h:range`

The structure engine can immediately assess weekly trend, 4h structure, and FVGs from full historical context.