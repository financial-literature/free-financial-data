# Twelve Data

Stocks, FX and crypto bars from one tidy API — the cleanest schema among the free tiers.

- **Published by:** Twelve Data
- **Site:** <https://twelvedata.com/>
- **Documentation:** <https://twelvedata.com/docs>
- **Covers:** global; equities, fx, crypto, indices
- **History from:** 2000s
- **Cost and limits:** Free: 800 credits/day, 8/min · paid tiers from about $30/month
- **Key:** Sign up at twelvedata.com; the key is instant. The 'demo' key answers a few symbols (AAPL, EUR/USD) for testing.
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

When you want one API and one schema for prices across asset classes — daily or intraday bars for a US or global stock, an FX pair, a crypto pair — and a free tier with clear limits you can plan around.

**Not for:** Deep history (many symbols start in the 2000s), fundamentals in depth (a light set on paid tiers), anything you will redistribute without a plan.

## Before you trust the number

**Units.** Prices in the instrument's currency; datetime in the exchange's timezone unless you set timezone=UTC. Values are strings in the JSON — cast them.

**Revisions.** Adjusted and unadjusted prices are both offered (adjust=all); corporate actions change history.

**Traps**

- Credits, not requests: one time_series call is one credit, but some endpoints cost more.
- The demo key works only for a handful of symbols; a 'symbol not found' with demo is not a real error.
- Outputsize defaults to 30 bars; set it explicitly.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `time_series · AAPL 1day` | Daily OHLC for a stock | United States |
| `time_series · 1min–1h` | Intraday bars | global |
| `time_series · USD/KRW` | An FX pair, intraday | Korea |
| `time_series · BTC/USD` | Bitcoin bars | global |

## Code

### Daily bars for one stock

File: [`recipes/twelvedata_daily_bars_for_one_stock.py`](../recipes/twelvedata_daily_bars_for_one_stock.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
KEY = "demo"   # works for AAPL; use your own key for anything else
u = f"https://api.twelvedata.com/time_series?symbol=AAPL&interval=1day&outputsize=100&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
```

**Google Sheets:** =IMPORTDATA("https://api.twelvedata.com/time_series?symbol=AAPL&interval=1day&outputsize=100&apikey=demo&format=CSV")

**How to read it:** Closes are unadjusted by default; add &adjust=all before computing long-run returns.

### An FX pair at 1-hour bars

File: [`recipes/twelvedata_an_fx_pair_at_1_hour_bars.py`](../recipes/twelvedata_an_fx_pair_at_1_hour_bars.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_TWELVEDATA_KEY"
u = f"https://api.twelvedata.com/time_series?symbol=USD/KRW&interval=1h&outputsize=200&timezone=UTC&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
```

**Google Sheets:** =IMPORTDATA with &format=CSV.

**How to read it:** Intraday FX bars from an aggregator are indicative; the daily fix from the central bank is the reference.

### Several symbols in one call

File: [`recipes/twelvedata_several_symbols_in_one_call.py`](../recipes/twelvedata_several_symbols_in_one_call.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_TWELVEDATA_KEY"
u = f"https://api.twelvedata.com/time_series?symbol=AAPL,MSFT,BTC/USD&interval=1day&outputsize=30&apikey={KEY}"
j = requests.get(u, timeout=30).json()
closes = {s: pd.Series({v["datetime"]: float(v["close"]) for v in j[s]["values"]}) for s in j}
print(pd.DataFrame(closes).sort_index().tail())
```

**Google Sheets:** One IMPORTDATA per symbol.

**How to read it:** Each symbol in the batch costs a credit; the free tier's 8-per-minute limit applies to symbols, not calls.

## Licence of the data

Twelve Data terms: personal and internal use on the free tier; redistribution and commercial display need a paid plan.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/twelvedata/)
