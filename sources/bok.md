# BOK ECOS

Korea's base rate, won, CPI and household credit — the Bank of Korea's own statistics API.

- **Published by:** Bank of Korea
- **Site:** <https://ecos.bok.or.kr/>
- **Documentation:** <https://ecos.bok.or.kr/api/>
- **Covers:** Korea; rates, macro, fx, prices, money
- **History from:** 1960s
- **Cost and limits:** Free key · 10,000 calls/day; the 'sample' key answers at most 10 rows per query
- **Key:** Register at ecos.bok.or.kr/api (Korean interface; email confirmation). The literal key 'sample' answers queries of up to 10 rows for testing.
- **Formats:** json, xml, browser
- **Last check:** code ran, 2026-12-19

## When to use it

Anything Korean and monetary: the base rate, market rates, USD/KRW, CPI, household credit, money supply — from the institution that publishes them, with history FRED does not carry.

**Not for:** Korean company filings (OpenDART), KOSPI prices (KRX or a market-data API), anything outside Korea.

## Before you trust the number

**Units.** Rates in percent; USD/KRW in won per dollar; CPI as an index (2020 = 100); credit in ₩ billions.

**Revisions.** CPI is final; credit and money aggregates are revised.

**Traps**

- Statistic codes (722Y001) and item codes (0101000) are numeric and their labels are Korean — the card maps the ones we use.
- The URL path encodes frequency (D, M, Q, A) and the date format must match it (YYYYMMDD, YYYYMM, YYYYQn, YYYY).
- The API returns strings; cast DATA_VALUE to float.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `722Y001 · 0101000` | What is the Bank of Korea's base rate? | Korea |
| `901Y009 · 0` | What is Korean inflation? (index → 12-month change) | Korea |
| `731Y001 · 0000001` | Won per dollar, daily | Korea |
| `817Y002 · 010210000` | Where is the 10-year KTB yield? | Korea |
| `151Y005` | Is household credit growing? | Korea |

## Code

### The base rate, monthly

File: [`recipes/bok_the_base_rate_monthly.py`](../recipes/bok_the_base_rate_monthly.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# statistic 722Y001 (Bank of Korea base rate), item 0101000, monthly — last ten months
import requests, pandas as pd
KEY = "sample"   # the sample key answers at most 10 rows; use your own free key for history
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/10/722Y001/M/202601/202612/0101000"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m"))["DATA_VALUE"].astype(float)
print(s.tail())
```

**Google Sheets:** No native JSON import — use the Python recipe and export CSV.

**How to read it:** Compare with CPI inflation (recipe 2) to see whether Korean policy is restrictive in real terms.

### Korean CPI as a 12-month rate

File: [`recipes/bok_korean_cpi_as_a_12_month_rate.py`](../recipes/bok_korean_cpi_as_a_12_month_rate.py). Not part of our weekly check. Try it before you rely on it.

```python
# statistic 901Y009 (consumer price index), item 0 (all items), monthly
import requests, pandas as pd
KEY = "YOUR_ECOS_KEY"   # the sample key answers at most 10 rows
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/200/901Y009/M/201001/202612/0"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m"))["DATA_VALUE"].astype(float)
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Korea's target is 2%; the index is 2020 = 100 and rebased every five years — the rate is unaffected, the level is not.

### Won per dollar, daily

File: [`recipes/bok_won_per_dollar_daily.py`](../recipes/bok_won_per_dollar_daily.py). Not part of our weekly check. Try it before you rely on it.

```python
# statistic 731Y001 (exchange rates), item 0000001 (USD), daily
import requests, pandas as pd
KEY = "YOUR_ECOS_KEY"   # the sample key answers at most 10 rows
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/100/731Y001/D/20260101/20261231/0000001"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m%d"))["DATA_VALUE"].astype(float)
print(s.tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Won per dollar: a rising number is a weaker won. Set it beside FRED's broad dollar index to separate 'won weak' from 'dollar strong'.

## Licence of the data

Data the Bank lists as public data are free to use with attribution to the Bank of Korea; for anything else, link or ask.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/bok/)
