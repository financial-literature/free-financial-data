# World Bank Indicators API

Annual macro for every country with one indicator code — the quickest cross-country table on the web.

- **Published by:** World Bank
- **Site:** <https://data.worldbank.org/>
- **Documentation:** <https://datahelpdesk.worldbank.org/knowledgebase/articles/889392>
- **Covers:** global; macro, prices, labour, commodities
- **History from:** 1960
- **Cost and limits:** No key · 15,000 rows per page
- **Key:** no
- **Formats:** json, xml, csv, xlsx
- **Last check:** had a problem, 2026-12-19

## When to use it

When the question is 'across countries' and annual is fine — growth, inflation, unemployment, debt, population — or you need the Pink Sheet's monthly commodity prices (energy, metals, food) with history to 1960.

**Not for:** Anything monthly or daily for one country (its central bank or statistics office), the latest year (World Bank data lag national sources by months), market prices.

## Before you trust the number

**Units.** Per indicator: percent, current US dollars, constant dollars, index. Country codes are ISO-3 (KOR, not KR); aggregates (WLD, EAS) are available too.

**Revisions.** Annual updates in spring; national revisions flow through with a lag.

**Traps**

- The JSON returns a two-element array: metadata first, data second.
- The most recent year is often null — use mrnev (most recent non-empty value) or drop nulls.
- Pink Sheet is a spreadsheet, not the API; read the xlsx.
- Multi-country requests (KR;JP;…) and some mrv= requests have answered 502 while single-country, date-range calls worked — loop countries and ask for date=YYYY:YYYY when that happens.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `FP.CPI.TOTL.ZG` | Inflation, any country, annual | global |
| `NY.GDP.MKTP.KD.ZG` | Real GDP growth, any country | global |
| `SL.UEM.TOTL.ZS` | Unemployment, any country | global |
| `Pink Sheet · CRUDE_BRENT` | Brent, monthly, since 1960 | global |
| `Pink Sheet · GOLD` | Gold, monthly, since 1960 | global |
| `GC.DOD.TOTL.GD.ZS` | How indebted is a government? | global |

## Code

### Inflation for a set of countries

File: [`recipes/worldbank_inflation_for_a_set_of_countries.py`](../recipes/worldbank_inflation_for_a_set_of_countries.py). Part of our weekly check; it had a problem on 2026-12-19.

```python
# one call per country (the multi-country form KR;JP and some larger requests answered 502 when we checked)
import requests, pandas as pd
out = {}
for c in ["KR", "JP", "SG", "US", "DE"]:
    u = f"https://api.worldbank.org/v2/country/{c}/indicator/FP.CPI.TOTL.ZG?format=json&mrv=5"
    rows = requests.get(u, timeout=30).json()[1]
    out[rows[0]["country"]["value"]] = {r["date"]: r["value"] for r in rows}
print(pd.DataFrame(out).sort_index().round(1))
```

**Google Sheets:** No native JSON import — use the site's CSV download, or the Python recipe.

**How to read it:** Annual averages: a country can have 8% in the annual figure and 2% by December. Use it for the cross-country table, not the latest month.

### The Pink Sheet: monthly commodity prices since 1960

File: [`recipes/worldbank_the_pink_sheet_monthly_commodity_prices_since_1960.py`](../recipes/worldbank_the_pink_sheet_monthly_commodity_prices_since_1960.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
u = "https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Historical-Data-Monthly.xlsx"
df = pd.read_excel(u, sheet_name="Monthly Prices", skiprows=4)
df = df.rename(columns={df.columns[0]: "month"}).dropna(subset=["month"])
print(df[["month", "CRUDE_BRENT", "GOLD", "WHEAT_US_HRW"]].tail())
```

**Google Sheets:** Import the xlsx.

**How to read it:** Nominal US dollars; the 'Monthly Indices' sheet has the energy, metals and food indices in real terms.

### Unemployment across a region

File: [`recipes/worldbank_unemployment_across_a_region.py`](../recipes/worldbank_unemployment_across_a_region.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.worldbank.org/v2/country/EAS/indicator/SL.UEM.TOTL.ZS?format=json&mrv=10"
rows = requests.get(u, timeout=30).json()[1]
print(pd.DataFrame([(r["date"], r["value"]) for r in rows], columns=["year", "East Asia & Pacific"]))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Modelled ILO estimates — comparable across countries, but not the number a national statistics office quotes.

## Licence of the data

CC BY 4.0 for most datasets: free to use and redistribute with attribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/worldbank/)
