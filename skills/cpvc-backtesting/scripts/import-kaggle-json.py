#!/usr/bin/env python3
"""Import Kaggle BTC CSVs into 5m-catchup klines.db.

Usage:
    python3 scripts/import-kaggle.py

Expects CSV files in ~/.hermes/data/kaggle-btc/ from the
novandraanugrah/bitcoin-historical-datasets-2018-2024 dataset.

Uses INSERT OR IGNORE so overlapping timestamps (live engine data) are skipped.
"""
import csv
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB = Path("~/.hermes/5m-catchup/klines.db").expanduser()
DATA = Path("~/.hermes/data/kaggle-btc").expanduser()

TF_MAP = {
    "btc_15m_data_2018_to_2025.csv": "15m",
    "btc_1h_data_2018_to_2025.csv": "1h",
    "btc_4h_data_2018_to_2025.csv": "4h",
    "btc_1d_data_2018_to_2025.csv": "1d",
}

def parse_dt(s):
    s = s.strip().replace(" UTC", "")
    dt = datetime.strptime(s, "%Y-%m-%d %H:%M:%S.%f")
    return int(dt.replace(tzinfo=timezone.utc).timestamp() * 1000)

conn = sqlite3.connect(str(DB))
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
cur = conn.cursor()

for fname, tf in sorted(TF_MAP.items()):
    fpath = DATA / fname
    if not fpath.exists():
        print(f"  SKIP {fname}")
        continue

    print(f"  {tf}: {fpath.name} ...")
    rows = []
    with open(fpath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row.get("Open time") or not row["Open time"].strip():
                continue
            open_ms = parse_dt(row["Open time"])
            if not row.get("Close time") or not row["Close time"].strip():
                close_ms = open_ms + {"15m": 900000, "1h": 3600000, "4h": 14400000, "1d": 86400000}.get(tf, 3600000)
            else:
                close_ms = parse_dt(row["Close time"])
            rows.append((tf, open_ms, close_ms, float(row["Open"]), float(row["High"]), float(row["Low"]), float(row["Close"]), float(row["Volume"])))

    inserted = 0
    skipped = 0
    for i in range(0, len(rows), 5000):
        batch = rows[i:i + 5000]
        for r in batch:
            cur.execute(
                "INSERT OR IGNORE INTO klines (timeframe, open_time, close_time, open, high, low, close, volume) VALUES (?,?,?,?,?,?,?,?)", r
            )
            if cur.rowcount > 0:
                inserted += 1
            else:
                skipped += 1
        conn.commit()
        print(f"    {i + len(batch)}/{len(rows)} (inserted={inserted}, skipped={skipped})")

    print(f"  {tf}: {inserted} new, {skipped} skipped (duplicates)")

conn.close()
print(f"\nDone. DB: {DB}")
print(f"Rows: 15m=~295K, 1h=~74K, 4h=~18K, 1d=~3K (2018–2025)")
