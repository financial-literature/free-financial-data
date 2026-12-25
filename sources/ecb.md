# ECB Data Portal

The FRED of Europe: euro-area rates, inflation, money and bank lending, SDMX under the hood.

- **Published by:** European Central Bank
- **Site:** <https://data.ecb.europa.eu/>
- **Documentation:** <https://data.ecb.europa.eu/help/api/overview>
- **Covers:** euro area, European Union; macro, rates, prices, fx, money
- **History from:** 1999
- **Cost and limits:** No key · fair use; long queries can time out
- **Key:** no
- **Formats:** csv, json, sdmx
- **Last check:** code ran, 2026-12-19

## When to use it

Any euro-area question — the deposit facility rate, HICP, M3, bank lending, government yields, the euro's reference rates — where you want the ECB's own series rather than a mirror. National detail (Germany, Italy, Spain) is here too, keyed by REF_AREA.

**Not for:** EU statistics that are not monetary (Eurostat: GDP, unemployment, national CPIs), UK data (Bank of England), anything before 1999 (national central banks or FRED's historical series).

## Before you trust the number

**Units.** Rates in percent, HICP as an annual rate of change (ANR) or an index — the last key segment says which. Exchange rates are units of currency per euro.

**Revisions.** Monetary aggregates and lending are revised for two months; HICP flash estimates are replaced by final figures two weeks later.

**Traps**

- Three policy rates (DFR, MRO, MLF); since 2024 the deposit facility rate is the operational one.
- Series keys are long dotted strings; copy them from the series page URL rather than guessing.
- csvdata puts the value in OBS_VALUE and the period in TIME_PERIOD; the JSON format is SDMX-JSON and awkward in pandas.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `FM.B.U2.EUR.4F.KR.DFR.LEV` | What is the ECB's policy rate? (deposit facility) | euro area |
| `ICP.M.U2.N.000000.4.ANR` | What is euro-area inflation? (HICP, annual rate) | euro area |
| `EXR.D.USD.EUR.SP00.A` | Dollars per euro, daily reference | euro area |
| `BSI.M.U2.Y.V.M30.X.1.U2.2300.Z01.E` | Is M3 growing? | euro area |
| `BSI.M.U2.Y.U.A20.A.1.U2.2250.Z01.E` | Are banks lending to households? | euro area |
| `IRS.M.U2.L.L40.CI.0000.EUR.N.Z` | Euro-area 10-year government yield | euro area |

## Code

### Euro-area inflation, monthly, as a rate

File: [`recipes/ecb_euro_area_inflation_monthly_as_a_rate.py`](../recipes/ecb_euro_area_inflation_monthly_as_a_rate.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# HICP all-items, annual rate of change, euro area (already a rate)
import pandas as pd
u = "https://data-api.ecb.europa.eu/service/data/ICP/M.U2.N.000000.4.ANR?format=csvdata&startPeriod=2015-01"
df = pd.read_csv(u)
s = df.set_index(pd.PeriodIndex(df.TIME_PERIOD, freq="M").to_timestamp())["OBS_VALUE"]
print(s.tail(6))
```

**Google Sheets:** =IMPORTDATA("https://data-api.ecb.europa.eu/service/data/ICP/M.U2.N.000000.4.ANR?format=csvdata&startPeriod=2015-01")

**How to read it:** This series is already a 12-month rate; do not difference it again. The flash estimate lands on the last working day of the month.

### The deposit facility rate, daily

File: [`recipes/ecb_the_deposit_facility_rate_daily.py`](../recipes/ecb_the_deposit_facility_rate_daily.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
u = "https://data-api.ecb.europa.eu/service/data/FM/B.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=2019-01-01"
df = pd.read_csv(u)
s = df.set_index(pd.to_datetime(df.TIME_PERIOD))["OBS_VALUE"]
print(s.drop_duplicates().tail(8))    # only the changes
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Steps, not a line: the series only moves on Governing Council decision days. Compare the level with HICP to get the real policy rate.

### Reference exchange rates: dollars per euro

File: [`recipes/ecb_reference_exchange_rates_dollars_per_euro.py`](../recipes/ecb_reference_exchange_rates_dollars_per_euro.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
u = "https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?format=csvdata&startPeriod=2024-01-01"
df = pd.read_csv(u)
s = df.set_index(pd.to_datetime(df.TIME_PERIOD))["OBS_VALUE"]
print(s.tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** One fix per day at about 16:00 CET; the ECB rate is the reference for contracts, not a trading price.

## Licence of the data

ECB data are free to use and redistribute with attribution ('Source: ECB').

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/ecb/)
