# Live Klines Data Pipeline

Builds 5m OHLCV candles from the HL data collector's trade JSONL files.

## Architecture

```
hl-data-collector (Rust daemon, PID 58010, launchd)
  ├── L2 snapshots @ 5s  →  ~/.hermes/data/hyperliquid/YYYY-MM-DD/l2_*.jsonl
  └── Individual trades   →  ~/.hermes/data/hyperliquid/YYYY-MM-DD/trades_*.jsonl
                                    │
                                    ▼
build-klines.py (Python, cron every 5m, no_agent)
  └── Reads trades JSONL
  └── Aggregates into 5m OHLCV candles
  └── Upserts into klines.db
                                    │
                                    ▼
klines.db (SQLite, ~650K 5m candles)
  ├── Feeds CPVC backtesting (batch-sweep, validate-configs)
  ├── Feeds Rust executor (klines WS)
  └── Updated live every 5min via cron
```

## Cron Job

```
hermes cron create --name hl-klines-builder \
  --schedule "every 5m" \
  --script build-klines.py \
  --no-agent \
  --deliver local
```

- no_agent: runs the Python script directly, no LLM overhead
- deliver: local — output goes to cron log, not to user
- Silent when no new data (weekends, data collector idle). Only prints when trades exist.

## Data Collector

The hl-data-collector Rust binary runs as a launchd daemon:
- PID: 58010
- Agent plist: user LaunchAgents dir, label `ai.hermes.hl-data-collector`
- Source: ~/hermes/5m-catchup/src/bin/hl-data-collector.rs
- Collects: L2 order book (20 levels) @ 5s, individual trades via HL WebSocket
- Storage: ~1GB/month, JSONL format, daily rotation

## Setup

1. The data collector must be running (check ps aux | grep hl-data-collector)
2. build-klines.py depends on trade files existing in the data directory
3. First run: imports all trades from today's file. Subsequent runs: upserts (updates existing candles, inserts new ones)
4. The Kaggle import provides historical data before the data collector era

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| "No new candles in 142 min" alert | Data collector down or klines not being built | Check ps aux | grep hl-data-collector, check cron |
| build-klines.py finds 0 candles | No trades today or trade file doesn't exist | Check data directory |
| klines.db stuck at old date | build-klines cron not running | Run manually to test |
