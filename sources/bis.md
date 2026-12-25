# BIS Data Portal

Policy rates for 38 economies, credit, property prices and effective exchange rates on one SDMX API.

- **Published by:** Bank for International Settlements
- **Site:** <https://data.bis.org/>
- **Documentation:** <https://stats.bis.org/api-doc/v2/>
- **Covers:** global; rates, macro, fx, money
- **History from:** 1946
- **Cost and limits:** No key · fair use
- **Key:** no
- **Formats:** csv, json, sdmx
- **Last check:** code ran, 2026-12-19

## When to use it

When the question is cross-country — which central banks are cutting, where private credit is highest relative to GDP, real property prices by country, effective exchange rates — and you want one source with one format instead of thirty national ones.

**Not for:** A single country's latest decision the day it happens (the national central bank), inflation and GDP (IMF, World Bank, OECD), anything about markets rather than institutions.

## Before you trust the number

**Units.** Policy rates in percent; credit as a percent of GDP or in national currency; property prices as indices (2010 = 100), nominal and real; EERs as indices (2020 = 100).

**Revisions.** Credit and property data are revised as national sources revise; policy rates are not.

**Traps**

- Keys are dotted (D.US for daily United States); the dataflow name (WS_CBPOL) selects the dataset.
- Effective exchange rates: a rising index is a stronger currency — the opposite of most bilateral quotes.
- Credit-to-GDP gaps are the BIS's own construction (HP filter) and lag by a quarter.
- Daily data for several countries is a large response; ask monthly (M.) unless you need the decision dates, and allow a long timeout.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `WS_CBPOL · D.US` | Policy rates, cross-country | global |
| `WS_TC · P.A.M.770.A` | How indebted is the private sector? | global |
| `WS_SPP · R.628` | Are house prices rising in real terms? | global |
| `WS_EER · D.N.B` | Is a currency strong against its trading partners? | global |

## Code

### Policy rates, several countries, one call

File: [`recipes/bis_policy_rates_several_countries_one_call.py`](../recipes/bis_policy_rates_several_countries_one_call.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# central bank policy rates, monthly, for the US, euro area, Japan and Korea
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CBPOL/1.0/M.US+XM+JP+KR?format=csv&startPeriod=2022-01"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=120).text))
wide = df.pivot(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE")
print(wide.tail())
```

**Google Sheets:** =IMPORTDATA with the same URL, then a pivot table.

**How to read it:** Same axis, same dates: the spread between US and Japanese rates is the carry that moved the yen in 2022–24.

### Credit to the private sector as a share of GDP

File: [`recipes/bis_credit_to_the_private_sector_as_a_share_of_gdp.py`](../recipes/bis_credit_to_the_private_sector_as_a_share_of_gdp.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/1.0/Q.US+KR+CN+JP.P.A.M.770.A?format=csv&startPeriod=2010-01-01"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=120).text))
print(df.pivot(index="TIME_PERIOD", columns="BORROWERS_CTY", values="OBS_VALUE").tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Korea's household credit ratio above 100% of GDP is the number behind every BOK decision.

### Real property prices by country

File: [`recipes/bis_real_property_prices_by_country.py`](../recipes/bis_real_property_prices_by_country.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q.US+KR+DE+AU.R.628?format=csv&startPeriod=2015-01-01"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=120).text))
print(df.pivot(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Real (inflation-adjusted) indices at 2010 = 100 make the German and Korean booms comparable.

## Licence of the data

BIS terms: free to use and redistribute with attribution; some series carry national restrictions noted in the metadata.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/bis/)
