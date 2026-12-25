# FRED

The macro library: 840,000 series, one id each, with the longest histories on the free web.

- **Published by:** Federal Reserve Bank of St. Louis
- **Site:** <https://fred.stlouisfed.org/>
- **Documentation:** <https://fred.stlouisfed.org/docs/api/fred/>
- **Covers:** United States, global; macro, rates, prices, labour, fx
- **History from:** 1947
- **Cost and limits:** CSV: no key · API: free key, 120 requests/min
- **Key:** None for CSV or the Excel add-in; a free key for the JSON API (fred.stlouisfed.org/docs/api/api_key.html).
- **Formats:** csv, json, excel-addin
- **Last check:** code ran, 2026-12-19

## When to use it

Any US macro question — rates, inflation, jobs, GDP — and most international mirrors (OECD, IMF and BIS series are republished here). Reach for it first when you need an official series with a long history and an id that will not change under you.

**Not for:** Company fundamentals (EDGAR), intraday or per-ticker prices (Twelve Data, Polygon, Stooq), and anything real-time — FRED updates on the agencies' release calendar, usually the same morning.

## Before you trust the number

**Units.** Percent, percent change and index are three different things and the same id is often offered as all three — read the Units line before you compare. Monthly values are stamped on the first of the month.

**Revisions.** FRED shows today's revised history. The number people saw at the time lives in ALFRED (alfred.stlouisfed.org), the vintage archive.

**Traps**

- CPIAUCSL is an index (1982–84 = 100), not an inflation rate — take the 12-month percent change.
- Daily series such as DGS10 carry '.' on holidays; pass na_values='.' and resample before joining to monthly data.
- Discontinued series stay online with no warning in the CSV — check the last observation date.
- Large downloads — three or more ids, or two long daily series — arrive from fredgraph.csv as a zip (README + CSV), not a CSV; pandas over the bare URL fails with a decode error. Fetch with requests and unzip when the content type says application/zip, or ask for one id at a time.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `T10Y2Y` | Is the curve inverted? | United States |
| `DGS10` | Where is the 10-year yield? | United States |
| `DGS2` | Where is the 2-year yield? | United States |
| `FEDFUNDS` | What is the Fed's rate, monthly average? | United States |
| `CPIAUCSL` | What is US inflation doing? (index → pct_change(12)) | United States |
| `UNRATE` | Is the job market cracking? | United States |
| `IC4WSA` | Are layoffs rising? (4-week initial claims) | United States |
| `GDPC1` | Is the US economy growing? (real GDP) | United States |
| `DTWEXBGS` | Is the dollar strong? (broad index) | global |
| `DEXKOUS` | Won per dollar, daily | Korea |
| `DEXJPUS` | Yen per dollar, daily | Japan |
| `DEXUSEU` | Dollars per euro, daily | euro area |
| `AHETPI` | Are wages keeping up? | United States |
| `M2SL` | Is money supply growing? | United States |
| `CSUSHPINSA` | Are house prices rising? (Case-Shiller) | United States |
| `SOFR` | What is the overnight funding rate? | United States |

## Code

### Your own yield-curve chart, five lines

File: [`recipes/fred_your_own_yield_curve_chart_five_lines.py`](../recipes/fred_your_own_yield_curve_chart_five_lines.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# 10-year minus 2-year Treasury spread, monthly, since 1980
import pandas as pd
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y2Y"
df = pd.read_csv(url, index_col="observation_date", parse_dates=True, na_values=".")
spread = df["T10Y2Y"].resample("ME").last()["1980":]
print(spread.tail())      # spread.plot(title="10y − 2y spread, pp")
```

**Google Sheets:** =IMPORTDATA("https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y2Y")

**How to read it:** Historically the loud moment is the un-inversion — the spread turning positive again — not the inversion itself. Percentage points, not percent.

### Real wage growth, one line

File: [`recipes/fred_real_wage_growth_one_line.py`](../recipes/fred_real_wage_growth_one_line.py). Not part of our weekly check. Try it before you rely on it.

```python
# average hourly earnings minus CPI, both as 12-month changes
import pandas as pd
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=AHETPI,CPIAUCSL"
df = pd.read_csv(url, index_col="observation_date", parse_dates=True, na_values=".")
yoy = df.pct_change(12) * 100
real = (yoy["AHETPI"] - yoy["CPIAUCSL"]).dropna()
print(real.tail(12).round(2))
```

**Google Sheets:** =IMPORTDATA("https://fred.stlouisfed.org/graph/fredgraph.csv?id=AHETPI,CPIAUCSL") then two helper columns for the 12-row percent change.

**How to read it:** Negative means pay rose slower than prices. Both series are monthly and seasonally adjusted, so the subtraction is fair.

### The number they saw at the time (ALFRED vintages)

File: [`recipes/fred_the_number_they_saw_at_the_time_alfred_vintages.py`](../recipes/fred_the_number_they_saw_at_the_time_alfred_vintages.py). Not part of our weekly check. Try it before you rely on it.

```python
# real GDP as it was published on a given day — needs a free API key
import requests, pandas as pd
KEY = "YOUR_FRED_KEY"
u = ("https://api.stlouisfed.org/fred/series/observations?series_id=GDPC1"
     f"&realtime_start=2020-07-30&realtime_end=2020-07-30&api_key={KEY}&file_type=json")
obs = requests.get(u, timeout=30).json()["observations"]
df = pd.DataFrame(obs)[["date", "value"]].set_index("date").astype(float)
print(df.tail(4))     # Q2 2020 as first reported, before revisions
```

**Google Sheets:** Use the Python recipe; ALFRED vintages are not exposed as a plain CSV.

**How to read it:** Compare the vintage to today's GDPC1 to see the size of revisions — for 2020 Q2 the first print and the current value differ by billions.

## Licence of the data

FRED terms of use: most series free to use with attribution; a minority of third-party series restrict redistribution — the series page says which.

**Attribution:** Cite the series id and 'FRED, Federal Reserve Bank of St. Louis'.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/fred/)
