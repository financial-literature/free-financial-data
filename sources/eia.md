# EIA API

Oil, gas and power prices, stocks and production — the energy side of every inflation story.

- **Published by:** US Energy Information Administration
- **Site:** <https://www.eia.gov/opendata/>
- **Documentation:** <https://www.eia.gov/opendata/documentation.php>
- **Covers:** United States, global; energy, commodities, prices
- **History from:** 1986
- **Cost and limits:** Free key · 5,000 rows per request
- **Key:** Register at eia.gov/opendata/register.php; DEMO_KEY works for a quick test with a low limit.
- **Formats:** json, xml, csv
- **Last check:** code ran, 2026-12-19

## When to use it

When energy is the question — spot and futures prices, weekly crude and product inventories, production, natural gas storage — and you want the official series with history rather than a quote page.

**Not for:** Intraday prices (a futures feed), non-energy commodities (World Bank Pink Sheet, CFTC for positioning), non-US power markets.

## Before you trust the number

**Units.** Dollars per barrel (crude), per million Btu (gas), cents per kWh (power); stocks in thousand barrels. Weekly data are for the week ending Friday, released Wednesday.

**Revisions.** Weekly petroleum data are revised in the monthly report; monthly figures are the ones to trust for history.

**Traps**

- The v2 API needs facets and data[] parameters spelled exactly; a missing data[0]=value returns metadata only.
- Series ids from the old v1 API still work through the seriesid route, but the route names differ.
- Sorting defaults to ascending; ask for sort[0][direction]=desc to get recent rows first.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `RWTC` | What is WTI spot? | United States |
| `RBRTE` | What is Brent spot? | global |
| `WCESTUS1` | Are crude stocks building or drawing? | United States |
| `NW2_EPG0_SWO_R48_BCF` | How full is gas storage? | United States |
| `RNGWHHD` | What is Henry Hub gas? | United States |

## Code

### WTI spot, daily

File: [`recipes/eia_wti_spot_daily.py`](../recipes/eia_wti_spot_daily.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# Cushing WTI spot price, most recent 60 days
import requests, pandas as pd
KEY = "DEMO_KEY"   # replace with your free key; DEMO_KEY is rate-limited
u = ("https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key=" + KEY + "&frequency=daily&data[0]=value"
     "&facets[series][]=RWTC&sort[0][column]=period&sort[0][direction]=desc&length=60")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
print(s.tail())
```

**Google Sheets:** No native JSON import — use the Python recipe or FRED's DCOILWTICO mirror with =IMPORTDATA.

**How to read it:** A $10 move in crude is roughly a 0.3–0.4 point move in headline CPI a few months later, via gasoline.

### Weekly crude inventories (the Wednesday number)

File: [`recipes/eia_weekly_crude_inventories_the_wednesday_number.py`](../recipes/eia_weekly_crude_inventories_the_wednesday_number.py). Not part of our weekly check. Try it before you rely on it.

```python
# US commercial crude stocks excluding SPR, weekly
import requests, pandas as pd
KEY = "YOUR_EIA_KEY"
u = ("https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=" + KEY + "&frequency=weekly&data[0]=value"
     "&facets[series][]=WCESTUS1&sort[0][column]=period&sort[0][direction]=desc&length=104")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
print(s.diff().tail(8))      # weekly build (+) or draw (−), thousand barrels
```

**Google Sheets:** Use the Python recipe.

**How to read it:** The market trades the surprise against the API/consensus estimate, not the level. Seasonal: builds in spring, draws in summer.

### Natural gas storage vs the 5-year average

File: [`recipes/eia_natural_gas_storage_vs_the_5_year_average.py`](../recipes/eia_natural_gas_storage_vs_the_5_year_average.py). Not part of our weekly check. Try it before you rely on it.

```python
# working gas in underground storage, weekly, lower 48
import requests, pandas as pd
KEY = "YOUR_EIA_KEY"
u = ("https://api.eia.gov/v2/natural-gas/stor/wkly/data/?api_key=" + KEY + "&frequency=weekly&data[0]=value"
     "&facets[series][]=NW2_EPG0_SWO_R48_BCF&sort[0][column]=period&sort[0][direction]=desc&length=300")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
wk = s.groupby(s.index.isocalendar().week)
print(pd.DataFrame({"latest": s.tail(1), "5y_avg_same_week": wk.mean().loc[s.index[-1].isocalendar().week]}))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Storage is read against the same week's five-year average; the deviation drives Henry Hub more than the level.

## Licence of the data

US government work, public domain.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/eia/)
