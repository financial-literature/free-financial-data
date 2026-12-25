# Binance public API

Candles down to one minute for every spot pair on the largest exchange — no key for market data.

- **Published by:** Binance
- **Site:** <https://www.binance.com/en/binance-api>
- **Documentation:** <https://developers.binance.com/docs/binance-spot-api-docs/rest-api>
- **Covers:** global; crypto
- **History from:** 2017
- **Cost and limits:** No key for market data · 6,000 request weight/min per IP
- **Key:** No key for public market data. Geo-restricted: US users are routed to binance.us, which has its own API.
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

When you need exchange-level detail — candles at any interval, the order book, trades, funding rates on futures — from one venue, with history to 2017 and monthly CSV dumps at data.binance.vision for bulk.

**Not for:** A market-wide price (CoinGecko aggregates), fiat on-ramps, anything where one exchange's outage matters, use from a restricted jurisdiction.

## Before you trust the number

**Units.** Prices in the quote asset (USDT for BTCUSDT — a stablecoin, not dollars); klines are arrays: [open time, open, high, low, close, volume, close time, quote volume, trades, …].

**Revisions.** Not revised.

**Traps**

- USDT pairs are not USD pairs; the stablecoin has traded off par.
- Klines return at most 1,000 rows per call; walk startTime for history.
- Timestamps are milliseconds; the close time is inclusive.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `klines · BTCUSDT 1d` | Bitcoin daily candles on one exchange | global |
| `klines · 1m` | Crypto intraday candles | global |
| `depth` | The order book right now | global |

## Code

### Daily candles for BTCUSDT

File: [`recipes/binance_daily_candles_for_btcusdt.py`](../recipes/binance_daily_candles_for_btcusdt.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=365"
cols = ["open_time", "open", "high", "low", "close", "volume", "close_time", "quote_vol", "trades", "tb_base", "tb_quote", "ignore"]
df = pd.DataFrame(requests.get(u, timeout=30).json(), columns=cols)
df["date"] = pd.to_datetime(df.open_time, unit="ms")
print(df.set_index("date")[["open", "high", "low", "close", "volume"]].astype(float).tail())
```

**Google Sheets:** No native JSON import — use the Python recipe or the monthly CSV dumps at data.binance.vision.

**How to read it:** Volume is in BTC; quote_vol is in USDT and is the one to compare across pairs.

### One-minute candles for the last day

File: [`recipes/binance_one_minute_candles_for_the_last_day.py`](../recipes/binance_one_minute_candles_for_the_last_day.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.binance.com/api/v3/klines?symbol=ETHUSDT&interval=1m&limit=1000"
df = pd.DataFrame(requests.get(u, timeout=30).json()).iloc[:, :6]
df.columns = ["open_time", "open", "high", "low", "close", "volume"]
df["time"] = pd.to_datetime(df.open_time, unit="ms")
print(df.set_index("time")[["close", "volume"]].astype(float).tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** 1,000 minutes is under 17 hours; page with startTime for more.

### Bulk history from the data dumps

File: [`recipes/binance_bulk_history_from_the_data_dumps.py`](../recipes/binance_bulk_history_from_the_data_dumps.py). Not part of our weekly check. Try it before you rely on it.

```python
# monthly zipped CSVs: https://data.binance.vision/?prefix=data/spot/monthly/klines/BTCUSDT/1d/
import pandas as pd
u = "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/BTCUSDT-1d-2025-12.zip"
df = pd.read_csv(u, compression="zip", header=None).iloc[:, :6]
df.columns = ["open_time", "open", "high", "low", "close", "volume"]
print(df.head())
```

**Google Sheets:** Import the CSV.

**How to read it:** The dumps have no header row; newer files use microsecond timestamps — check the magnitude.

## Licence of the data

Binance API terms: market data for personal use; redistribution restricted.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/binance/)
