# Kaggle BTC Dataset — novandraanugrah/bitcoin-historical-datasets-2018-2024

Public domain (CC0) dataset on Kaggle. 24,941 downloads. 7+ years of Binance BTCUSDT data.

## Files

| File | Rows | Size | Period |
|------|------|------|--------|
| `btc_15m_data_2018_to_2025.csv` | ~295K | 43 MB | 2018-01 – 2026-06 |
| `btc_1h_data_2018_to_2025.csv` | ~74K | 11 MB | 2018-01 – 2026-06 |
| `btc_4h_data_2018_to_2025.csv` | ~18K | 2.8 MB | 2018-01 – 2026-06 |
| `btc_1d_data_2018_to_2025.csv` | ~3K | 501 KB | 2018-01 – 2026-06 |

No 5m data. Use `--tick 15m` for historical CPVC runs.

## Columns

Open time, Open, High, Low, Close, Volume, Close time, Quote asset volume, Number of trades, Taker buy base asset volume, Taker buy quote asset volume, Ignore

Timestamps: `"2018-01-01 00:00:00.000000"` UTC. Some 1d CSV rows have " UTC" suffix.

## Download flow

1. Requirements: Kaggle API token (KGAT_ prefix), the MCP python package (see the mcp project's install docs)
2. Config: Add `mcp_servers.kaggle` with `url` + `Authorization: Bearer` header to `config.yaml`
3. Restart gateway: `hermes gateway restart`
4. Use MCP tool `download_dataset` to get signed GCS URL (3-day expiry)
5. Download + unzip to `~/.hermes/data/kaggle-btc/`
6. Run `python3 scripts/import-kaggle.py` to load into klines.db

## MCP tools consumed

- `search_datasets` — find by owner/dataset slug
- `get_dataset_info` — metadata, size, license
- `list_dataset_files` — file list with sizes
- `download_dataset` — returns signed GCS download URL

## Notes

- INSERT OR IGNORE means recent live-engine data (June 2026) is preserved on re-import
- Download URL expires in 3 days; re-request via MCP if needed
- The import script is at `~/.hermes/skills/trading/cpvc-backtesting/scripts/import-kaggle.py`
