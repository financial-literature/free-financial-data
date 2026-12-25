# Polygon.io

now called Massive: US stocks, options, FX and crypto from one API; the free plan is end-of-day only.

- **Published by:** Massive (formerly Polygon.io)
- **Site:** <https://massive.com/>
- **Documentation:** <https://massive.com/docs/rest/quickstart>
- **Covers:** United States; equities, options, crypto, fx
- **History from:** 2000s
- **Cost and limits:** Free (Basic): 5 calls/min, end-of-day, 2 years of history · individual plans from $29/month (stocks: 5 years, 15-minute delay), $199/month for real-time
- **Key:** Sign up at massive.com; keys issued under the Polygon.io name still work.
- **Formats:** json, csv
- **Last check:** needs your own key, 2026-12-19

## When to use it

When you are building something and want an API with proper docs, SDKs and a path to real-time — US stocks first, options and crypto beside them — and can live with the free tier's five calls a minute while you prototype.

**Not for:** Non-US markets (EODHD, Twelve Data), macro (FRED), real-time or 15-minute-delayed data on the free plan (paid only), anything commercial or redistributed on an individual plan.

## Before you trust the number

**Units.** Prices in US dollars; timestamps are Unix milliseconds — convert with unit='ms'. Aggregates are adjusted by default (adjusted=true).

**Revisions.** Adjusted aggregates change with corporate actions.

**Traps**

- Five calls a minute on the free plan, counted per asset class — add a sleep or the API returns 429. A paid options plan does not lift the limit on stocks.
- The previous-close endpoint is the cheapest way to get today's price; aggregates for a range cost one call regardless of length.
- Options tickers have their own format (O:AAPL260117C00200000).
- Two Python packages: polygon-api-client calls api.polygon.io, massive calls api.massive.com. Massive says both run in parallel 'for an extended period' and gives no end date, so use the new one for new code.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `aggs · 1/day` | Daily OHLC for a US stock | United States |
| `aggs · 1/minute` | Minute bars (free plan: after the close, 2 years back) | United States |
| `options aggs` | Option contract prices (free plan: end of day) | United States |
| `crypto aggs` | Crypto bars | global |

## Code

### Daily aggregates for a stock

File: [`recipes/polygon_daily_aggregates_for_a_stock.py`](../recipes/polygon_daily_aggregates_for_a_stock.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_POLYGON_KEY"
u = f"https://api.massive.com/v2/aggs/ticker/AAPL/range/1/day/2026-01-01/2026-09-08?adjusted=true&sort=asc&limit=500&apiKey={KEY}"
df = pd.DataFrame(requests.get(u, timeout=30).json()["results"])
df["date"] = pd.to_datetime(df.t, unit="ms")
print(df.set_index("date")[["o", "h", "l", "c", "v"]].tail())
```

**Google Sheets:** No native JSON import — use the Python recipe.

**How to read it:** Columns are single letters (o h l c v); vw is the volume-weighted average price.

### Previous close for a list

File: [`recipes/polygon_previous_close_for_a_list.py`](../recipes/polygon_previous_close_for_a_list.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, time
KEY = "YOUR_POLYGON_KEY"
for t in ["AAPL", "MSFT", "NVDA"]:
    j = requests.get(f"https://api.massive.com/v2/aggs/ticker/{t}/prev?adjusted=true&apiKey={KEY}", timeout=30).json()
    print(t, j["results"][0]["c"])
    time.sleep(13)   # free tier: 5 calls a minute
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Yesterday's close, adjusted; for a longer list the free tier takes minutes — plan around it.

### An option contract's daily bars

File: [`recipes/polygon_an_option_contract_s_daily_bars.py`](../recipes/polygon_an_option_contract_s_daily_bars.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_POLYGON_KEY"
u = f"https://api.massive.com/v2/aggs/ticker/O:AAPL260117C00200000/range/1/day/2026-01-01/2026-09-08?apiKey={KEY}"
print(requests.get(u, timeout=30).json().get("resultsCount"))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** The ticker encodes underlying, expiry (YYMMDD), C/P and strike × 1000. On the free plan you get end-of-day bars, two years back.

## Licence of the data

Massive's market data terms (updated 3 November 2026): individual plans, free or paid, are for personal, non-commercial use. No sharing, republishing or building a service for other users; business use goes through separate business plans.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/polygon/)
