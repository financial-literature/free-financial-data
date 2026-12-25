# OECD Data Explorer

Leading indicators, CPI, unemployment and rates for the OECD's members and partners, harmonised.

- **Published by:** OECD
- **Site:** <https://data-explorer.oecd.org/>
- **Documentation:** <https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html>
- **Covers:** global; macro, prices, labour, rates
- **History from:** 1955
- **Cost and limits:** No key · fair use
- **Key:** no
- **Formats:** csv, json, sdmx
- **Last check:** code ran, 2026-12-19

## When to use it

When you need the OECD's harmonised monthly series — leading indicators, harmonised unemployment, CPI, long-term rates — across countries in one format, or the OECD's own datasets (productivity, tax, trade in value added).

**Not for:** A country's own release-day number (its statistics office), non-OECD countries beyond the partner set, daily market data.

## Before you trust the number

**Units.** Per dataset: index (CLI, amplitude-adjusted, 100 = trend), percent (unemployment, rates), index or growth (CPI).

**Revisions.** CLIs are revised with each release as source data revise; the last few months are the least reliable.

**Traps**

- Dataflow ids are long (OECD.SDD.STES,DSD_STES@DF_CLI,4.1) and the key has many dimensions — copy the URL from the Data Explorer's 'developer API' panel.
- format=csvfilewithlabels gives readable columns; plain csv gives codes.
- CLI turning points are the point; the level around 100 means little.
- sdmx.oecd.org refuses generic script user-agents (Cloudflare error 1010); send one that names you.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `DF_CLI · LI` | Is the cycle turning? (leading indicator) | global |
| `DF_IALFS_UNE_M` | Harmonised unemployment, any OECD country | global |
| `DF_FINMARK · IRLT` | Long-term rates, cross-country | global |
| `DF_PRICES · CPI` | CPI, harmonised across the OECD | global |

## Code

### Composite leading indicator, monthly

File: [`recipes/oecd_composite_leading_indicator_monthly.py`](../recipes/oecd_composite_leading_indicator_monthly.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# CLI, amplitude adjusted, United States
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,4.1/USA.M.LI...AA...H"
     "?format=csvfilewithlabels&startPeriod=2022-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df[["TIME_PERIOD", "OBS_VALUE"]].tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Look for the turn: three consecutive months up after a decline is the signal the OECD itself uses.

### Harmonised unemployment, several countries

File: [`recipes/oecd_harmonised_unemployment_several_countries.py`](../recipes/oecd_harmonised_unemployment_several_countries.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/USA+JPN+KOR+DEU..._Z.Y._T.Y_GE15..M"
     "?format=csvfilewithlabels&startPeriod=2024-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df.pivot_table(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Harmonised (ILO definition) — comparable across countries, unlike the national headline rates.

### Long-term interest rates, OECD-wide

File: [`recipes/oecd_long_term_interest_rates_oecd_wide.py`](../recipes/oecd_long_term_interest_rates_oecd_wide.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,4.0/USA+JPN+DEU+KOR.M.IRLT.PA.....?format=csvfilewithlabels&startPeriod=2023-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df.pivot_table(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Monthly averages of 10-year government yields; the spread between countries is the term-premium and credit story.

## Licence of the data

OECD terms: free to use and redistribute with attribution; some datasets from third parties are restricted.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/oecd/)
