# NY Fed Markets Data

SOFR, EFFR and the repo rates, published by the desk that computes them.

- **Published by:** Federal Reserve Bank of New York
- **Site:** <https://markets.newyorkfed.org/>
- **Documentation:** <https://markets.newyorkfed.org/static/docs/markets-api.html>
- **Covers:** United States; rates
- **History from:** 2016
- **Cost and limits:** No key · no published limit
- **Key:** no
- **Formats:** json, csv, xml
- **Last check:** code ran, 2026-12-19

## When to use it

When the question is about money-market plumbing — where overnight rates actually printed, volumes, percentiles — or you need SOFR the day it is published rather than after FRED's mirror.

**Not for:** Term rates and the yield curve (Treasury, FRED), policy decisions (the FOMC statement), anything before 2016 (SOFR starts 2018, with an indicative history).

## Before you trust the number

**Units.** Percent, annualised, on US business days; volumes in billions of dollars. Percentiles are of the underlying transactions.

**Revisions.** Rates are occasionally republished the same day if a data error is found; the API flags revised prints.

**Traps**

- SOFR is secured and spikes at quarter-ends and tax dates — a spike is plumbing, not policy.
- EFFR is the rate the Fed targets a range for; the target range itself is not in this API (use FRED DFEDTARU).
- The 'last N' endpoints count business days.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `SOFR` | What is the overnight secured rate? | United States |
| `EFFR` | Where did fed funds actually trade? | United States |
| `OBFR` | Overnight bank funding rate | United States |

## Code

### SOFR, last 30 business days

File: [`recipes/nyfed_sofr_last_30_business_days.py`](../recipes/nyfed_sofr_last_30_business_days.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://markets.newyorkfed.org/api/rates/secured/sofr/last/30.json"
df = pd.DataFrame(requests.get(u, timeout=30).json()["refRates"])
s = df.set_index(pd.to_datetime(df.effectiveDate))["percentRate"].sort_index()
print(s.tail(10))
```

**Google Sheets:** =IMPORTDATA("https://markets.newyorkfed.org/api/rates/secured/sofr/last/30.csv")

**How to read it:** Compare SOFR to the top of the Fed's target range: SOFR printing above it for days is the funding-stress signal of 2019.

### EFFR against the target range

File: [`recipes/nyfed_effr_against_the_target_range.py`](../recipes/nyfed_effr_against_the_target_range.py). Not part of our weekly check. Try it before you rely on it.

```python
# effective fed funds (NY Fed) next to the target ceiling (FRED)
import requests, pandas as pd
e = pd.DataFrame(requests.get("https://markets.newyorkfed.org/api/rates/unsecured/effr/last/60.json", timeout=30).json()["refRates"])
effr = e.set_index(pd.to_datetime(e.effectiveDate))["percentRate"].sort_index()
top = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU", index_col="observation_date", parse_dates=True, na_values=".")["DFEDTARU"]
print(pd.concat([effr, top], axis=1).dropna().tail())
```

**Google Sheets:** =IMPORTDATA for both CSVs and a VLOOKUP by date.

**How to read it:** EFFR normally sits a few basis points below the ceiling. Drifting toward the ceiling means reserves are getting scarce.

### Repo volumes: how much money moves overnight

File: [`recipes/nyfed_repo_volumes_how_much_money_moves_overnight.py`](../recipes/nyfed_repo_volumes_how_much_money_moves_overnight.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://markets.newyorkfed.org/api/rates/secured/sofr/last/250.json"
df = pd.DataFrame(requests.get(u, timeout=30).json()["refRates"])
df["date"] = pd.to_datetime(df.effectiveDate)
print(df.set_index("date")[["percentRate", "volumeInBillions"]].resample("ME").mean().tail(6).round(2))
```

**Google Sheets:** =IMPORTDATA on the CSV URL and a pivot table.

**How to read it:** Volume in the trillions is normal now; a volume drop with a rate spike is the combination to notice.

## Licence of the data

Public; cite the Federal Reserve Bank of New York.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/nyfed/)
