# Frankfurter

ECB reference rates as a clean JSON API — thirty currencies, history to 1999, no key.

- **Published by:** Frankfurter (open source, ECB data)
- **Site:** <https://frankfurter.dev/>
- **Documentation:** <https://frankfurter.dev/>
- **Covers:** global, euro area; fx
- **History from:** 1999
- **Cost and limits:** No key · no published limit; self-hostable
- **Key:** no
- **Formats:** json
- **Last check:** code ran, 2026-12-19

## When to use it

When you need reference exchange rates — one fix per day, any base, any of thirty currencies, back to 1999 — with the simplest API on this list, for charts, conversions and notebooks.

**Not for:** Intraday rates or Asian-morning freshness (the ECB fixes at about 16:00 CET), currencies outside the ECB's list, anything requiring a trading price.

## Before you trust the number

**Units.** Units of the quote currency per one unit of the base; the ECB's own base is the euro and other bases are cross-computed.

**Revisions.** Not revised.

**Traps**

- One fix per business day; weekends and ECB holidays return the previous fix.
- Cross rates via the euro can differ slightly from a direct market quote.
- The date range endpoint returns a dict keyed by date; pandas needs a transpose.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `latest?base=USD` | Today's reference rates against the dollar | global |
| `..?base=USD&symbols=KRW` | Won per dollar, daily reference | Korea |
| `..?base=USD&symbols=JPY` | Yen per dollar, daily reference | Japan |
| `..?base=EUR&symbols=USD` | Dollars per euro, daily reference | euro area |

## Code

### A pair's daily history

File: [`recipes/frankfurter_a_pair_s_daily_history.py`](../recipes/frankfurter_a_pair_s_daily_history.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://api.frankfurter.dev/v1/2024-01-01..?base=USD&symbols=KRW,JPY"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["rates"]).T
df.index = pd.to_datetime(df.index)
print(df.sort_index().tail())
```

**Google Sheets:** No native JSON import — use the Python recipe, or ECB's CSV endpoint on the ECB card.

**How to read it:** Won and yen per dollar; both rising is a dollar move, one rising is a local one.

### Latest rates for one base

File: [`recipes/frankfurter_latest_rates_for_one_base.py`](../recipes/frankfurter_latest_rates_for_one_base.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
j = requests.get("https://api.frankfurter.dev/v1/latest?base=SGD", timeout=30).json()
print(j["date"]); print(pd.Series(j["rates"]).sort_values().head())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Cross rates computed through the euro from the same fix.

### Convert a series into another currency

File: [`recipes/frankfurter_convert_a_series_into_another_currency.py`](../recipes/frankfurter_convert_a_series_into_another_currency.py). Not part of our weekly check. Try it before you rely on it.

```python
# a monthly series in USD (say, an index) into EUR at month-end fixes
import requests, pandas as pd
fx = pd.DataFrame(requests.get("https://api.frankfurter.dev/v1/2023-01-01..?base=USD&symbols=EUR", timeout=30).json()["rates"]).T
fx.index = pd.to_datetime(fx.index)
monthly = fx["EUR"].resample("ME").last()
print(monthly.tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Resample to the same frequency as the series you are converting before multiplying.

## Licence of the data

MIT-licensed software serving ECB reference rates; the ECB permits free use with attribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/frankfurter/)
