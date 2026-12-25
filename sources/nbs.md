# China NBS data portal

China's GDP, CPI, PMI, retail and industrial data — the official portal, browser export only.

- **Published by:** National Bureau of Statistics of China
- **Site:** <https://data.stats.gov.cn/english/>
- **Documentation:** <https://data.stats.gov.cn/english/easyquery.htm>
- **Covers:** China; macro, prices
- **History from:** 1999
- **Cost and limits:** No key · the portal refuses scripted pulls (403); export from the browser
- **Key:** no
- **Formats:** browser, xlsx
- **Last check:** by hand only, 2026-12-19

## When to use it

When you need the official Chinese number — GDP by quarter, CPI, the NBS manufacturing PMI, retail sales, industrial output, fixed-asset investment — and want the NBS table itself rather than a wire summary.

**Not for:** Anything automated: the portal blocks scripts. Use FRED or the World Bank for Chinese series you need to pull regularly, and the People's Bank of China for monetary data.

## Before you trust the number

**Units.** Growth rates are year-on-year percent, often reported as cumulative year-to-date ('Jan–Aug'). CPI is a year-on-year rate, not an index. PMI is a diffusion index (50 = no change).

**Revisions.** Annual GDP is revised; monthly data are rarely revised but the January–February figures are combined because of the New Year.

**Traps**

- Cumulative year-to-date growth is not the monthly growth — check the column header.
- Quarterly GDP is published as a year-on-year rate first; quarter-on-quarter comes later and is seasonally adjusted.
- The English portal and the Chinese portal do not always carry the same tables.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `Monthly Data · CPI` | What is Chinese inflation? | China |
| `Quarterly Data · GDP` | Is China's economy growing? | China |
| `Monthly Data · Manufacturing PMI` | Is Chinese manufacturing expanding? | China |
| `Monthly Data · Total Retail Sales` | Is the Chinese consumer spending? | China |

## Code

### Browser export, then pandas

File: [`recipes/nbs_browser_export_then_pandas.py`](../recipes/nbs_browser_export_then_pandas.py). Not part of our weekly check. Try it before you rely on it.

```python
# 1. data.stats.gov.cn/english → Monthly Data → pick indicators → Download (xlsx)
# 2. read the file
import pandas as pd
df = pd.read_excel("Monthly_Data.xlsx", skiprows=2)
print(df.head())
```

**Google Sheets:** File → Import the downloaded file.

**How to read it:** Check whether a column is monthly or cumulative before charting; the header says 'accumulated' when it is.

### The same headline series without the portal

File: [`recipes/nbs_the_same_headline_series_without_the_portal.py`](../recipes/nbs_the_same_headline_series_without_the_portal.py). Not part of our weekly check. Try it before you rely on it.

```python
# FRED mirrors the headline Chinese series (OECD-sourced), pullable by script
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CHNCPIALLMINMEI"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print((df.iloc[:, 0].pct_change(12) * 100).dropna().tail(6).round(1))
```

**Google Sheets:** =IMPORTDATA with the FRED URL.

**How to read it:** Mirrors lag the NBS release by days to weeks; for release-day numbers use the portal or the NBS press release.

### NBS PMI on release day

File: [`recipes/nbs_nbs_pmi_on_release_day.py`](../recipes/nbs_nbs_pmi_on_release_day.py). Not part of our weekly check. Try it before you rely on it.

```python
# the manufacturing PMI is published on the last day of the month in the NBS press release;
# the portal table is Monthly Data → Purchasing Managers' Index → Manufacturing PMI (browser export)
import pandas as pd
df = pd.read_excel("PMI.xlsx", skiprows=2)
print(df.head())
```

**Google Sheets:** Import the export.

**How to read it:** 50 is the line between expansion and contraction; the sub-indices (new orders, employment) tell the direction before the headline.

## Licence of the data

Official statistics; free to cite with attribution to NBS.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/nbs/)
