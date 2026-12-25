# SingStat Table Builder API

Singapore's CPI, GDP, jobs and trade by table id — no key.

- **Published by:** Department of Statistics Singapore
- **Site:** <https://tablebuilder.singstat.gov.sg/>
- **Documentation:** <https://tablebuilder.singstat.gov.sg/view-api/for-developers>
- **Covers:** Singapore; macro, prices, labour
- **History from:** 1960s
- **Cost and limits:** No key · fair use
- **Key:** no
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

For Singapore's real-economy statistics from the source — CPI, GDP, unemployment, retail sales, trade — each as a table id you can pull as JSON. The monetary side (S$NEER, SORA, MAS statistics) sits with the Monetary Authority of Singapore's API portal, which needs a free key.

**Not for:** Rates and exchange rates (MAS), Singapore stock prices (SGX or a market-data API), regional comparisons (World Bank, OECD).

## Before you trust the number

**Units.** CPI as an index (2024 = 100) and as year-on-year change in separate tables; GDP in S$ millions at chained 2015 prices and as growth rates; unemployment as a percent.

**Revisions.** GDP advance estimates are revised twice; CPI is final.

**Traps**

- Table ids look like M213751 (CPI, monthly, 2024 base); find them with the Table Builder search or its resourceid API before pulling.
- The JSON nests rows under Data → row → columns; flatten before using.
- Quarterly GDP is published as year-on-year and as quarter-on-quarter annualised — two different columns.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `M213751` | What is Singapore inflation? | Singapore |
| `M014811` | Is Singapore's economy growing? | Singapore |
| `M182341` | What is Singapore's unemployment rate? | Singapore |
| `M602121` | Are retail sales growing? | Singapore |

## Code

### Singapore CPI, all items

File: [`recipes/singstat_singapore_cpi_all_items.py`](../recipes/singstat_singapore_cpi_all_items.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# table M213751: CPI by division, monthly (2024 = 100)
import requests, pandas as pd
u = "https://tablebuilder.singstat.gov.sg/api/table/tabledata/M213751?seriesNoORrowNo=1&limit=120"
j = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
row = j["Data"]["row"][0]
df = pd.DataFrame(row["columns"])
s = df.set_index(pd.to_datetime(df.key, format="%Y %b"))["value"].astype(float).sort_index()
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
```

**Google Sheets:** Import the downloaded CSV.

**How to read it:** Singapore has no inflation target; MAS steers the exchange rate instead. Core inflation (ex accommodation and private transport) is the series MAS watches.

### Real GDP growth by quarter

File: [`recipes/singstat_real_gdp_growth_by_quarter.py`](../recipes/singstat_real_gdp_growth_by_quarter.py). Not part of our weekly check. Try it before you rely on it.

```python
# table M014811: GDP at 2015 prices, quarterly, year-on-year growth
import requests, pandas as pd
u = "https://tablebuilder.singstat.gov.sg/api/table/tabledata/M014811?seriesNoORrowNo=1&limit=40"
j = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
df = pd.DataFrame(j["Data"]["row"][0]["columns"])
print(df.tail(8))
```

**Google Sheets:** Import the downloaded CSV.

**How to read it:** Advance estimates come about two weeks after quarter-end from the Ministry of Trade and Industry, before this table updates.

### Unemployment rate, quarterly

File: [`recipes/singstat_unemployment_rate_quarterly.py`](../recipes/singstat_unemployment_rate_quarterly.py). Not part of our weekly check. Try it before you rely on it.

```python
# table M182341: overall unemployment rate, seasonally adjusted
import requests, pandas as pd
u = "https://tablebuilder.singstat.gov.sg/api/table/tabledata/M182341?seriesNoORrowNo=1&limit=40"
j = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
df = pd.DataFrame(j["Data"]["row"][0]["columns"])
print(df.tail(8))
```

**Google Sheets:** Import the downloaded CSV.

**How to read it:** Resident and overall rates differ by about half a point; the resident rate is the political one.

## Licence of the data

Singapore Open Data Licence: free to use and redistribute with attribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/singstat/)
