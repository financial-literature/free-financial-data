# HKMA API

HIBOR, the base rate, the aggregate balance and the HKD peg's plumbing — a clean JSON API.

- **Published by:** Hong Kong Monetary Authority
- **Site:** <https://apidocs.hkma.gov.hk/>
- **Documentation:** <https://apidocs.hkma.gov.hk/>
- **Covers:** Hong Kong; rates, fx, money
- **History from:** 1990s
- **Cost and limits:** No key · 100 records per page
- **Key:** no
- **Formats:** json
- **Last check:** code ran, 2026-12-19

## When to use it

For Hong Kong's monetary mechanics — HIBOR fixings, the base rate (which follows the Fed), the aggregate balance (how much liquidity is left), the HKD spot rate against the 7.75–7.85 band — from the authority that runs the peg.

**Not for:** Hong Kong stock prices (HKEX or a market-data API), Hong Kong CPI and GDP (the Census and Statistics Department), mainland China data (NBS, PBOC).

## Before you trust the number

**Units.** Rates in percent; the aggregate balance in HK$ millions; the exchange rate in HKD per USD. Daily figures are business days.

**Revisions.** Not revised.

**Traps**

- The API pages at 100 records; use offset or filter by date to walk history.
- HIBOR has many tenors in one record (overnight, 1-week, 1-month…); pick the column.
- The base rate moves the day after each FOMC decision by construction.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `hk-interbank-ir-daily · ir_1m` | What is 1-month HIBOR? | Hong Kong |
| `daily-figures-interbank-liquidity · disc_win_base_rate` | What is the HKMA base rate? | Hong Kong |
| `daily-figures-interbank-liquidity · closing_balance` | How much liquidity is left? | Hong Kong |
| `er-eeri-daily · usd` | Where is HKD inside the peg band? | Hong Kong |

## Code

### HIBOR fixings, daily

File: [`recipes/hkma_hibor_fixings_daily.py`](../recipes/hkma_hibor_fixings_daily.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/monthly-statistical-bulletin/er-ir/hk-interbank-ir-daily?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_day)
print(df.set_index("date")[["ir_overnight", "ir_1m", "ir_3m"]].sort_index().tail())
```

**Google Sheets:** No native JSON import — use the Python recipe.

**How to read it:** 1-month HIBOR far below US 1-month SOFR means liquidity is ample; the gap closes as the aggregate balance shrinks.

### The aggregate balance and base rate

File: [`recipes/hkma_the_aggregate_balance_and_base_rate.py`](../recipes/hkma_the_aggregate_balance_and_base_rate.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/daily-monetary-statistics/daily-figures-interbank-liquidity?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_date)
print(df.set_index("date")[["disc_win_base_rate", "closing_balance"]].sort_index().tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** The closing balance falls when HKMA sells dollars to defend 7.85; a small balance is why HIBOR then jumps.

### HKD spot against the band

File: [`recipes/hkma_hkd_spot_against_the_band.py`](../recipes/hkma_hkd_spot_against_the_band.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/monthly-statistical-bulletin/er-ir/er-eeri-daily?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_day)
print(df.set_index("date")[["usd"]].sort_index().tail())     # HKD per USD; the band is 7.75–7.85
```

**Google Sheets:** Use the Python recipe.

**How to read it:** At 7.85 the HKMA buys HKD (draining liquidity); at 7.75 it sells. The position inside the band is the whole story.

## Licence of the data

Free to use with attribution to the HKMA.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/hkma/)
