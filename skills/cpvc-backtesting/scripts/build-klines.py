#!/usr/bin/env python3
"""Build 5m klines from HL data collector trade JSONL files. Upserts into klines.db.
Run every 5 min via cron (hermes cron hl-klines-builder, no_agent, local delivery).

Reads ~/.hermes/data/hyperliquid/YYYY-MM-DD/trades_YYYY-MM-DD.jsonl
Aggregates trades into 5-minute OHLCV candles.
Upserts into ~/.hermes/5m-catchup/klines.db.

Usage:
    python3 build-klines.py              # build today's klines
    python3 build-klines.py --date=2026-06-22  # build specific date
"""
import sqlite3, json, os, sys
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
import argparse

DATA_DIR = Path(Path(os.environ.get("REAL_HOME") or Path.home())) / ".hermes/data/hyperliquid"
KLINES_DB = Path(Path(os.environ.get("REAL_HOME") or Path.home())) / ".hermes/5m-catchup/klines.db"

def build_klines(date_str=None):
    if date_str:
        today = date_str
    else:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    
    trade_file = DATA_DIR / today / f"trades_{today}.jsonl"
    if not trade_file.exists():
        print(f"No trades file: {trade_file}")
        return 0

    # Aggregate trades into 5-min candle buckets
    candles = {}  # open_time (seconds) -> {o,h,l,c,vol}
    with open(trade_file) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            t = json.loads(line)
            ts_ms = t["time"]
            ts_5m = (ts_ms // 300000) * 300000
            px = float(t["px"])
            sz = float(t["sz"])
            key = ts_5m // 1000
            if key not in candles:
                candles[key] = {"o": px, "h": px, "l": px, "c": px, "v": 0.0}
            c = candles[key]
            c["h"] = max(c["h"], px)
            c["l"] = min(c["l"], px)
            c["c"] = px
            c["v"] += sz

    if not candles:
        print("No candles built from trades")
        return 0

    # Upsert into klines.db
    conn = sqlite3.connect(str(KLINES_DB))
    cur = conn.cursor()
    inserted = 0
    updated = 0
    for open_time, c in sorted(candles.items()):
        cur.execute("SELECT 1 FROM klines WHERE open_time=? AND timeframe='5m'",
                    (open_time * 1000,))
        if cur.fetchone():
            cur.execute("""
                UPDATE klines SET open=?, high=?, low=?, close=?, volume=?
                WHERE open_time=? AND timeframe='5m'
            """, (c["o"], c["h"], c["l"], c["c"], c["v"], open_time * 1000))
            updated += 1
        else:
            cur.execute("""
                INSERT INTO klines (open_time, timeframe, open, high, low, close, volume)
                VALUES (?, '5m', ?, ?, ?, ?, ?)
            """, (open_time * 1000, c["o"], c["h"], c["l"], c["c"], c["v"]))
            inserted += 1

    conn.commit()
    conn.close()
    print(f"Built {len(candles)} candles ({inserted} new, {updated} updated) from {trade_file}")
    return len(candles)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", help="Date in YYYY-MM-DD format")
    args = parser.parse_args()
    build_klines(args.date)
