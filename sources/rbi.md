# RBI DBIE

India's repo rate, rupee, inflation and banking statistics — the RBI's database, browser export.

- **Published by:** Reserve Bank of India
- **Site:** <https://data.rbi.org.in/>
- **Documentation:** <https://data.rbi.org.in/>
- **Covers:** India; rates, macro, fx, money
- **History from:** 1990s
- **Cost and limits:** No key · browser export (the portal is a JavaScript app)
- **Key:** no
- **Formats:** browser, xlsx, csv
- **Last check:** by hand only, 2026-12-19

## When to use it

For Indian monetary and banking series from the source — the repo rate, the RBI reference rate for USD/INR, bank credit, money supply, foreign exchange reserves — when the World Bank or FRED mirrors are too coarse or too slow.

**Not for:** Automated pulls (the portal is a JavaScript application; export by hand), Indian CPI and GDP (MOSPI), Indian equities (NSE or a market-data API).

## Before you trust the number

**Units.** Rates in percent; USD/INR in rupees per dollar; credit and money in ₹ crore (1 crore = 10 million); reserves in US$ millions.

**Revisions.** Banking data are revised in the following fortnight's release.

**Traps**

- Crore and lakh units — convert before comparing with anything else.
- The financial year runs April–March; 'FY26' means April 2025 to March 2026.
- Weekly banking data are for the fortnight ending on alternate Fridays.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `Key Rates · Repo Rate` | What is India's repo rate? | India |
| `Reference Rate · USD/INR` | Rupees per dollar, RBI reference | India |
| `Bank Credit` | Is bank credit growing? | India |
| `Foreign Exchange Reserves` | How large are India's reserves? | India |

## Code

### Browser export, then pandas

File: [`recipes/rbi_browser_export_then_pandas.py`](../recipes/rbi_browser_export_then_pandas.py). Not part of our weekly check. Try it before you rely on it.

```python
# data.rbi.org.in → Statistics → select a table (e.g. Key Rates) → Export (xlsx/csv), then
import pandas as pd
df = pd.read_excel("RBI_export.xlsx", skiprows=3)
print(df.head())
```

**Google Sheets:** File → Import the export.

**How to read it:** Look for the unit line: crore, lakh or millions change the number by orders of magnitude.

### The same headline series by script (mirrors)

File: [`recipes/rbi_the_same_headline_series_by_script_mirrors.py`](../recipes/rbi_the_same_headline_series_by_script_mirrors.py). Not part of our weekly check. Try it before you rely on it.

```python
# FRED mirrors the Indian policy rate (INTDSRINM193N, discount rate) and USD/INR (DEXINUS)
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXINUS"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print(df.dropna().tail())
```

**Google Sheets:** =IMPORTDATA with the FRED URL.

**How to read it:** DEXINUS is the New York noon rate, not the RBI reference rate; they differ by a few paise.

### World Bank for the annual picture

File: [`recipes/rbi_world_bank_for_the_annual_picture.py`](../recipes/rbi_world_bank_for_the_annual_picture.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.worldbank.org/v2/country/IN/indicator/FP.CPI.TOTL.ZG?format=json&mrv=10"
df = pd.DataFrame(requests.get(u, timeout=30).json()[1])
print(df[["date", "value"]])
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Annual averages hide the monthly swings that move the RBI; use them for cross-country context only.

## Licence of the data

Free to use with attribution to the Reserve Bank of India.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/rbi/)
