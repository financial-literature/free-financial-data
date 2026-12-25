# BLS API

CPI, jobs and wages straight from the agency that measures them — before FRED mirrors them.

- **Published by:** US Bureau of Labor Statistics
- **Site:** <https://www.bls.gov/developers/>
- **Documentation:** <https://www.bls.gov/developers/api_signature_v2.htm>
- **Covers:** United States; prices, labour, macro
- **History from:** 1913
- **Cost and limits:** No key: 25 queries/day, 10 years per query · free key: 500/day, 20 years
- **Key:** Optional free registration key (data.bls.gov/registrationEngine) lifts the daily quota and allows 50 series per request.
- **Formats:** json, csv
- **Last check:** code ran, 2026-12-19

## When to use it

Release morning, when you want the official CPI, payrolls or unemployment number the moment it is out, and for the detailed CPI components (shelter, food, energy) that FRED carries only partly.

**Not for:** Long-history charting across many series (FRED is quicker), international comparisons (OECD, BIS), anything outside prices and labour.

## Before you trust the number

**Units.** CPI series are indexes (1982–84 = 100); the headline 'inflation' is the 12-month percent change of the not-seasonally-adjusted index. Payrolls are levels in thousands.

**Revisions.** Payrolls are revised in each of the next two releases and again at the annual benchmark; CPI is not revised except seasonal factors.

**Traps**

- CUUR = not seasonally adjusted, CUSR = seasonally adjusted: the 12-month change uses NSA, the month-on-month uses SA.
- The no-key quota is per IP address and resets daily — a loop can burn it in a minute.
- Series ids encode the survey: CU (CPI), LN (household survey), CE (payrolls).

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `CUUR0000SA0` | What is US inflation doing? (CPI-U, NSA index) | United States |
| `CUSR0000SA0` | Month-on-month CPI (seasonally adjusted) | United States |
| `LNS14000000` | What is the unemployment rate? | United States |
| `CES0000000001` | How many jobs were added? (nonfarm payrolls, thousands) | United States |
| `CES0500000003` | Are wages rising? (average hourly earnings, private) | United States |
| `CUUR0000SAH1` | Is shelter inflation cooling? | United States |

## Code

### CPI-U, 12-month change, no key

File: [`recipes/bls_cpi_u_12_month_change_no_key.py`](../recipes/bls_cpi_u_12_month_change_no_key.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# headline CPI-U (NSA index) → 12-month % change
import requests, pandas as pd
u = "https://api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0?startyear=2023&endyear=2026"
rows = requests.get(u, timeout=30).json()["Results"]["series"][0]["data"]
df = pd.DataFrame(rows)
df = df[df.period.str.startswith("M")]
df["date"] = pd.to_datetime(df.year + "-" + df.period.str[1:] + "-01")
s = pd.to_numeric(df.set_index("date")["value"], errors="coerce").sort_index()
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
```

**Google Sheets:** No native JSON import — use the Python recipe, or FRED's CSV of the same series (CPIAUCNS).

**How to read it:** The 12-month change is the number the news quotes. Anything under about 2% a year is what the Fed calls its target; the direction over three months matters more than one print.

### Payrolls and unemployment in one call

File: [`recipes/bls_payrolls_and_unemployment_in_one_call.py`](../recipes/bls_payrolls_and_unemployment_in_one_call.py). Not part of our weekly check. Try it before you rely on it.

```python
# two series in one POST (no key: up to 25 series per request, 10 years)
import requests, pandas as pd
body = {"seriesid": ["CES0000000001", "LNS14000000"], "startyear": "2022", "endyear": "2026"}
r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", json=body, timeout=30).json()
out = {}
for s in r["Results"]["series"]:
    d = pd.DataFrame(s["data"]); d = d[d.period.str.startswith("M")]
    d["date"] = pd.to_datetime(d.year + "-" + d.period.str[1:] + "-01")
    out[s["seriesID"]] = d.set_index("date")["value"].astype(float).sort_index()
df = pd.DataFrame(out); df["payroll_change_k"] = df["CES0000000001"].diff()
print(df.tail(6))
```

**Google Sheets:** Download the CSV from the Data Finder and File → Import.

**How to read it:** Payrolls are a level; the news reports the monthly change (diff). Unemployment comes from a different survey (households) — the two can disagree for months.

### Excel: the Data Finder without code

File: [`recipes/bls_excel_the_data_finder_without_code.py`](../recipes/bls_excel_the_data_finder_without_code.py). Not part of our weekly check. Try it before you rely on it.

```python
# the same numbers from the CSV the Data Finder exports (download first)
import pandas as pd
df = pd.read_csv("SeriesReport.csv", skiprows=11)   # header rows vary by export
print(df.head())
```

**Google Sheets:** File → Import the downloaded CSV; set the header row to the one starting 'Series ID'.

**How to read it:** The export shows one column per year and one row per month — pivot it back to a single date column before charting.

## Licence of the data

US government work, public domain. Cite BLS and the series id.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/bls/)
