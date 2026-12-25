# Bank of Canada Valet API

Canada's policy rate, CAD exchange rates and yields as a simple JSON/CSV API.

- **Published by:** Bank of Canada
- **Site:** <https://www.bankofcanada.ca/valet/docs>
- **Documentation:** <https://www.bankofcanada.ca/valet/docs>
- **Covers:** Canada; rates, fx, macro
- **History from:** 1990s
- **Cost and limits:** No key · fair use
- **Key:** no
- **Formats:** json, csv, xml
- **Last check:** code ran, 2026-12-19

## When to use it

For Canadian monetary and financial series from the source — the target for the overnight rate, USD/CAD and other exchange rates, benchmark bond yields, the Bank's own commodity price index — with an API that is a model of simplicity.

**Not for:** Canadian CPI, GDP and jobs (Statistics Canada), TSX prices, anything intraday.

## Before you trust the number

**Units.** Rates in percent; exchange rates in Canadian dollars per unit of foreign currency (FXUSDCAD = CAD per USD).

**Revisions.** Not revised.

**Traps**

- Series names are mnemonic (FXUSDCAD, V39079 for the overnight target) — look them up in the Valet series list.
- The 'recent' parameter counts observations, not days.
- Exchange rates are noon-free since 2017: one daily average rate at 16:30 ET.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `FXUSDCAD` | Canadian dollars per US dollar | Canada |
| `V39079` | What is the Bank of Canada's policy rate? | Canada |
| `BD.CDN.10YR.DQ.YLD` | Where is the 10-year Canada yield? | Canada |
| `BD.CDN.2YR.DQ.YLD` | Where is the 2-year Canada yield? | Canada |

## Code

### USD/CAD, daily

File: [`recipes/boc_usd_cad_daily.py`](../recipes/boc_usd_cad_daily.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=60"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame([(o["d"], float(o["FXUSDCAD"]["v"])) for o in j["observations"]], columns=["date", "cad_per_usd"])
print(df.set_index(pd.to_datetime(df.date))["cad_per_usd"].tail())
```

**Google Sheets:** =IMPORTDATA("https://www.bankofcanada.ca/valet/observations/FXUSDCAD/csv?recent=60")

**How to read it:** Canadian dollars per US dollar; a rising number is a weaker loonie. Oil (EIA's WTI) explains most of the medium-term moves.

### The policy rate

File: [`recipes/boc_the_policy_rate.py`](../recipes/boc_the_policy_rate.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/V39079/json?start_date=2020-01-01"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame([(o["d"], float(o["V39079"]["v"])) for o in j["observations"]], columns=["date", "target"])
print(df.drop_duplicates("target").tail(8))
```

**Google Sheets:** =IMPORTDATA with the CSV form.

**How to read it:** Eight fixed announcement dates a year; the Bank of Canada often moves before the Fed.

### Benchmark bond yields

File: [`recipes/boc_benchmark_bond_yields.py`](../recipes/boc_benchmark_bond_yields.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/group/bond_yields_benchmark/json?recent=10"
j = requests.get(u, timeout=30).json()
print(pd.DataFrame(j["observations"]).tail(3).T)
```

**Google Sheets:** =IMPORTDATA with the CSV form.

**How to read it:** The 2-year and 10-year benchmarks (BD.CDN.2YR.DQ.YLD, BD.CDN.10YR.DQ.YLD) give the Canadian curve.

## Licence of the data

Bank of Canada terms: free to use and redistribute with attribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/boc/)
