# IMF Data

Cross-country macro from the IMF's datasets (IFS, WEO, BOP, GFS) on a new SDMX API.

- **Published by:** International Monetary Fund
- **Site:** <https://data.imf.org/>
- **Documentation:** <https://data.imf.org/en/Resource-Pages/IMF-API>
- **Covers:** global; macro, prices, fx, rates
- **History from:** 1948
- **Cost and limits:** No key · fair use; the new API is still being completed
- **Key:** no
- **Formats:** json, csv, sdmx, browser
- **Last check:** code ran, 2026-12-19

## When to use it

When the question is cross-country and macro — reserves, current accounts, government finance, the WEO's growth and inflation projections — and you want the IMF's harmonised numbers rather than thirty national conventions.

**Not for:** High-frequency or market data (IFS is monthly at best), anything time-critical (national sources publish first), automated pulls from the old dataservices.imf.org host, which no longer resolves.

## Before you trust the number

**Units.** Depends on the dataset: percent of GDP for fiscal and external balances, index for CPI, national currency or US dollars for levels. WEO values beyond the current year are projections.

**Revisions.** WEO is re-issued twice a year (April, October) with updates in between; IFS follows national revisions.

**Traps**

- The API moved in 2025 to api.imf.org (SDMX 2.1); old dataservices.imf.org code stops working.
- Dataflow ids changed with the move (e.g. IMF.RES,WEO); check the dataflow list before hard-coding keys.
- Projections are mixed with history in the same series — mark the cut-off year.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `WEO · NGDP_RPCH` | What does the IMF expect for growth? | global |
| `WEO · PCPIPCH` | What does the IMF expect for inflation? | global |
| `IFS · reserves` | How large are a country's reserves? | global |
| `BOP · current account` | Is a country running a current-account deficit? | global |

## Code

### List the available dataflows

File: [`recipes/imf_list_the_available_dataflows.py`](../recipes/imf_list_the_available_dataflows.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# the new SDMX 2.1 API: what datasets exist
import requests, re
r = requests.get("https://api.imf.org/external/sdmx/2.1/dataflow", headers={"Accept": "application/vnd.sdmx.structure+xml;version=2.1"}, timeout=60)
flows = re.findall(r'<str:Dataflow[^>]*id="([^"]+)"[^>]*agencyID="([^"]+)"', r.text)
print(len(flows), "dataflows"); print(flows[:8])
```

**Google Sheets:** Import the export.

**How to read it:** Dataflow ids are AGENCY,ID pairs; the data endpoint takes /data/AGENCY,ID/key.

### A WEO series (browser export, then pandas)

File: [`recipes/imf_a_weo_series_browser_export_then_pandas.py`](../recipes/imf_a_weo_series_browser_export_then_pandas.py). Not part of our weekly check. Try it before you rely on it.

```python
# data.imf.org → World Economic Outlook → pick countries and indicators → Export CSV, then
import pandas as pd
df = pd.read_csv("WEO_export.csv")
print(df.head())
```

**Google Sheets:** Import the export.

**How to read it:** The 'estimates start after' column tells you where projections begin for each country.

### The same reserves series from FRED

File: [`recipes/imf_the_same_reserves_series_from_fred.py`](../recipes/imf_the_same_reserves_series_from_fred.py). Not part of our weekly check. Try it before you rely on it.

```python
# for scripted pulls of an IMF series FRED mirrors, use the FRED id (total reserves ex gold, Korea)
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=TRESEGKRM052N"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print(df.dropna().tail())
```

**Google Sheets:** =IMPORTDATA with the FRED URL.

**How to read it:** Reserves in US dollars; a fall during a currency slide is intervention, a fall during a dollar rally can be valuation.

## Licence of the data

IMF data are free to use with attribution; for commercial reuse the IMF asks you to write for permission first. WEO forecasts are IMF staff projections.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/imf/)
