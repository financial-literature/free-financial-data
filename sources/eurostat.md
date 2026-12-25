# Eurostat API

GDP, unemployment and prices for every EU member state, one dataset code each.

- **Published by:** Eurostat
- **Site:** <https://ec.europa.eu/eurostat/web/main/data/database>
- **Documentation:** <https://wikis.ec.europa.eu/display/EUROSTATHELP/API+-+Getting+started>
- **Covers:** European Union, euro area; macro, prices, labour
- **History from:** 1995
- **Cost and limits:** No key · fair use
- **Key:** no
- **Formats:** json, csv, sdmx, tsv
- **Last check:** code ran, 2026-12-19

## When to use it

When the question is cross-country inside the EU — which economies are growing, where unemployment is falling, national HICP components — or you want the flash estimates the moment Eurostat publishes them.

**Not for:** Monetary data (ECB), daily anything (Eurostat is monthly at best), non-EU countries (OECD, IMF, World Bank).

## Before you trust the number

**Units.** Depends on the dataset: HICP as annual rate (prc_hicp_manr) or index (prc_hicp_midx); GDP as chain-linked volumes or growth rates; unemployment as a percent of the labour force.

**Revisions.** Flash estimates are revised at the second and third releases; national accounts are revised for years.

**Traps**

- The JSON-stat format needs unpacking; the SDMX-CSV endpoint is easier in pandas.
- Filters are dimension=value pairs in the query string; the order of dimensions in the SDMX key follows the dataset's structure, not the alphabet.
- geo=EA means the euro area at current composition; EA19/EA20 fix the membership.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `prc_hicp_manr · CP00 · EA` | What is euro-area inflation? | euro area |
| `une_rt_m · TOTAL` | Where is unemployment falling in the EU? | European Union |
| `namq_10_gdp · B1GQ` | Which EU economies are growing? | European Union |
| `ei_bsco_m` | Consumer confidence, monthly | European Union |

## Code

### Euro-area HICP, annual rate, as CSV

File: [`recipes/eurostat_euro_area_hicp_annual_rate_as_csv.py`](../recipes/eurostat_euro_area_hicp_annual_rate_as_csv.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# SDMX 2.1 endpoint with a CSV format: HICP all-items annual rate, euro area
import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/prc_hicp_manr/M.RCH_A.CP00.EA"
     "?format=SDMX-CSV&startPeriod=2020-01")
df = pd.read_csv(u)
s = df.set_index(pd.PeriodIndex(df.TIME_PERIOD, freq="M").to_timestamp())["OBS_VALUE"]
print(s.tail(6))
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Compare with the ECB's own ICP series — same number, different portal; use whichever you already pull from.

### Unemployment across member states

File: [`recipes/eurostat_unemployment_across_member_states.py`](../recipes/eurostat_unemployment_across_member_states.py). Not part of our weekly check. Try it before you rely on it.

```python
# monthly unemployment rate, seasonally adjusted, total, all countries
import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/une_rt_m/M.SA.TOTAL.PC_ACT.T."
     "?format=SDMX-CSV&lastTimePeriod=1")
df = pd.read_csv(u)
print(df[["geo", "TIME_PERIOD", "OBS_VALUE"]].sort_values("OBS_VALUE"))
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** The spread between the lowest and highest rates is the euro area's structural story; a country's change over 12 months is the cyclical one.

### Real GDP growth, quarter on quarter, by country

File: [`recipes/eurostat_real_gdp_growth_quarter_on_quarter_by_country.py`](../recipes/eurostat_real_gdp_growth_quarter_on_quarter_by_country.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/namq_10_gdp/Q.CLV_PCH_PRE.SCA.B1GQ."
     "?format=SDMX-CSV&lastTimePeriod=2")
df = pd.read_csv(u)
print(df.pivot(index="geo", columns="TIME_PERIOD", values="OBS_VALUE").dropna())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Quarter-on-quarter, not annualised — multiply by roughly four to compare with the US SAAR convention.

## Licence of the data

Eurostat data are free to reuse with attribution (© European Union, Eurostat).

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/eurostat/)
