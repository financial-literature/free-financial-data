# Alpha Vantage

The best-known free stock API — daily bars, FX, some fundamentals — with a small daily quota.

- **Published by:** Alpha Vantage
- **Site:** <https://www.alphavantage.co/>
- **Documentation:** <https://www.alphavantage.co/documentation/>
- **Covers:** global; equities, fx, crypto, fundamentals
- **History from:** 2000s
- **Cost and limits:** Free: 25 requests/day (at the time of writing) · premium from $50/month
- **Key:** Claim a free key at alphavantage.co/support/#api-key; instant.
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

When you follow a tutorial or a library that already speaks Alpha Vantage, or want one call for a US company's overview (sector, PE, market cap) beside its prices — and 25 calls a day is enough.

**Not for:** Anything with more than a couple of dozen requests a day on the free key, deep history for non-US symbols, intraday at scale.

## Before you trust the number

**Units.** Prices in the listing currency; the TIME_SERIES_DAILY_ADJUSTED endpoint is premium — the free daily endpoint is unadjusted.

**Revisions.** Unadjusted history changes only with data corrections; adjusted endpoints reflect splits and dividends.

**Traps**

- The daily quota is small and the error comes back as a 200 with an 'Information' message, not an HTTP error — check for it.
- outputsize=compact (100 rows) is the default; full returns 20+ years.
- The demo key in the docs answers only the documented example URLs.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `TIME_SERIES_DAILY` | Daily OHLC for a stock | global |
| `OVERVIEW` | A company's headline ratios | United States |
| `FX_DAILY` | An FX pair, daily | global |
| `DIGITAL_CURRENCY_DAILY` | Crypto daily | global |

## Code

### Daily closes, full history

File: [`recipes/alphavantage_daily_closes_full_history.py`](../recipes/alphavantage_daily_closes_full_history.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
KEY = "demo"   # the demo key answers this IBM example; use your own key for anything else
u = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&outputsize=full&apikey={KEY}"
j = requests.get(u, timeout=30).json()
assert "Time Series (Daily)" in j, j
df = pd.DataFrame(j["Time Series (Daily)"]).T.astype(float).sort_index()
df.index = pd.to_datetime(df.index)
print(df["4. close"].tail())
```

**Google Sheets:** =IMPORTDATA("https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&outputsize=full&apikey=YOUR_KEY&datatype=csv")

**How to read it:** Unadjusted closes — for a total-return chart use the adjusted endpoint (premium) or a source that adjusts.

### Company overview in one call

File: [`recipes/alphavantage_company_overview_in_one_call.py`](../recipes/alphavantage_company_overview_in_one_call.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_ALPHAVANTAGE_KEY"
j = requests.get(f"https://www.alphavantage.co/query?function=OVERVIEW&symbol=IBM&apikey={KEY}", timeout=30).json()
print({k: j.get(k) for k in ["Name", "Sector", "MarketCapitalization", "PERatio", "DividendYield", "52WeekHigh", "52WeekLow"]})
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Vendor-computed ratios; when a number matters, check it against the filing on EDGAR.

### FX daily

File: [`recipes/alphavantage_fx_daily.py`](../recipes/alphavantage_fx_daily.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_ALPHAVANTAGE_KEY"
u = f"https://www.alphavantage.co/query?function=FX_DAILY&from_symbol=USD&to_symbol=KRW&outputsize=compact&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["Time Series FX (Daily)"]).T.astype(float).sort_index()
print(df.tail())
```

**Google Sheets:** =IMPORTDATA with &datatype=csv.

**How to read it:** Aggregated bank quotes; the central bank's fix (BOK 731Y001) is the reference.

## Licence of the data

Alpha Vantage terms: personal use on the free key; commercial display needs a premium plan.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/alphavantage/)
