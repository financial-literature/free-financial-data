# EODHD

End-of-day prices for 150,000 tickers on 60 exchanges, plus fundamentals — a free tier for testing.

- **Published by:** EOD Historical Data
- **Site:** <https://eodhd.com/>
- **Documentation:** <https://eodhd.com/financial-apis/>
- **Covers:** global; equities, fx, crypto, fundamentals, indices
- **History from:** 1980s
- **Cost and limits:** Free: 20 calls/day, US data only, 1 year of history · paid from about $20/month
- **Key:** Register at eodhd.com; the 'demo' token answers a few tickers (MCD.US, AAPL.US) for testing.
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

When coverage beyond the US matters — KOSPI or Nikkei constituents, European mid-caps — and you are prepared to pay a small monthly fee for it; the free tier is for testing the schema.

**Not for:** Free-tier production use (20 calls a day, US only, one year), tick data, anything you will redistribute.

## Before you trust the number

**Units.** Prices in the listing currency; adjusted_close carries splits and dividends. Exchange suffixes matter: .US, .KO (Korea), .TSE (Tokyo), .XETRA.

**Revisions.** Adjusted prices change with corporate actions; unadjusted only with corrections.

**Traps**

- The demo token works for a fixed set of tickers; a 'not found' with demo is not real.
- Symbols need the exchange suffix; 005930.KO is Samsung Electronics.
- The free tier returns one year of history no matter what you ask for.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `eod · MCD.US` | Daily OHLC and adjusted close for a stock | United States |
| `eod · 005930.KO` | Korean and Japanese tickers, daily | Korea |
| `fundamentals` | Statements and ratios for a ticker | global |
| `intraday` | Intraday bars | global |

## Code

### End-of-day bars, JSON

File: [`recipes/eodhd_end_of_day_bars_json.py`](../recipes/eodhd_end_of_day_bars_json.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
TOKEN = "demo"   # MCD.US works with demo; use your token for anything else
u = f"https://eodhd.com/api/eod/MCD.US?api_token={TOKEN}&fmt=json&from=2026-01-01"
df = pd.DataFrame(requests.get(u, timeout=30).json()).set_index("date")
print(df[["close", "adjusted_close", "volume"]].tail())
```

**Google Sheets:** =IMPORTDATA("https://eodhd.com/api/eod/MCD.US?api_token=demo&fmt=csv&from=2026-01-01")

**How to read it:** Adjusted close is the series for returns; close is what the tape showed that day.

### A Korean or Japanese ticker (paid plan)

File: [`recipes/eodhd_a_korean_or_japanese_ticker_paid_plan.py`](../recipes/eodhd_a_korean_or_japanese_ticker_paid_plan.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
TOKEN = "YOUR_EODHD_TOKEN"
u = f"https://eodhd.com/api/eod/005930.KO?api_token={TOKEN}&fmt=json&from=2025-01-01"   # Samsung Electronics
df = pd.DataFrame(requests.get(u, timeout=30).json()).set_index("date")
print(df[["close", "adjusted_close"]].tail())
```

**Google Sheets:** =IMPORTDATA with &fmt=csv.

**How to read it:** Won per share; compare with KRX's official close if a number matters.

### Fundamentals for one ticker

File: [`recipes/eodhd_fundamentals_for_one_ticker.py`](../recipes/eodhd_fundamentals_for_one_ticker.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests
TOKEN = "YOUR_EODHD_TOKEN"
j = requests.get(f"https://eodhd.com/api/fundamentals/AAPL.US?api_token={TOKEN}", timeout=60).json()
print(j["General"]["Name"], j["Highlights"]["MarketCapitalization"], j["Highlights"]["PERatio"])
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Vendor-normalised statements; for the filed number go to EDGAR's companyfacts.

## Licence of the data

EODHD terms: personal use on the free tier; redistribution and public display need a paid plan.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/eodhd/)
