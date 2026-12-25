# BNM OpenAPI

Malaysia's OPR, ringgit rates, KLIBOR and reserves — a documented JSON API with no key.

- **Published by:** Bank Negara Malaysia
- **Site:** <https://apikijangportal.bnm.gov.my/>
- **Documentation:** <https://apikijangportal.bnm.gov.my/openapi>
- **Covers:** Malaysia; rates, fx, money
- **History from:** 2004
- **Cost and limits:** No key · versioned Accept header required
- **Key:** No key, but send Accept: application/vnd.BNM.API.v1+json or the API returns an error.
- **Formats:** json
- **Last check:** code ran, 2026-12-19

## When to use it

For Malaysian monetary data from the source — the Overnight Policy Rate, exchange rates, KLIBOR, interest rates, international reserves — with a clean, documented API.

**Not for:** Malaysian CPI and GDP (the Department of Statistics Malaysia, OpenDOSM), Bursa Malaysia prices, regional comparisons (World Bank, BIS).

## Before you trust the number

**Units.** Rates in percent; exchange rates in ringgit per unit of foreign currency (buying and selling, at 09:00, 12:00 and 17:00 sessions); reserves in US$ billions.

**Revisions.** Not revised.

**Traps**

- Three daily sessions for exchange rates — pick one (1700 is the closing session).
- The OPR endpoint returns only changes; a year with no decision returns an empty list.
- The versioned Accept header is mandatory.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `opr` | What is Malaysia's policy rate? | Malaysia |
| `exchange-rate/USD` | Ringgit per dollar, daily | Malaysia |
| `klibor` | What is KLIBOR? | Malaysia |
| `msb/1.3` | How large are Malaysia's reserves? | Malaysia |

## Code

### OPR decisions by year

File: [`recipes/bnm_opr_decisions_by_year.py`](../recipes/bnm_opr_decisions_by_year.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
rows = []
for y in range(2020, 2027):
    rows += requests.get(f"https://api.bnm.gov.my/public/opr/year/{y}", headers=H, timeout=30).json().get("data", [])
df = pd.DataFrame(rows)
print(df[["date", "change_in_opr", "new_opr_level"]])
```

**Google Sheets:** No native JSON import — use the Python recipe.

**How to read it:** Malaysia moves in 25-basis-point steps and rarely; the level against CPI (from DOSM) is the real-rate story.

### Ringgit per dollar, closing session

File: [`recipes/bnm_ringgit_per_dollar_closing_session.py`](../recipes/bnm_ringgit_per_dollar_closing_session.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
u = "https://api.bnm.gov.my/public/exchange-rate/USD/year/2026?session=1700&quote=rm"
df = pd.DataFrame(requests.get(u, headers=H, timeout=30).json()["data"])
df = pd.json_normalize(df.to_dict("records"))
print(df[["date", "rate.buying_rate", "rate.selling_rate"]].tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Quote=rm gives ringgit per dollar: a rising number is a weaker ringgit.

### International reserves

File: [`recipes/bnm_international_reserves.py`](../recipes/bnm_international_reserves.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
u = "https://api.bnm.gov.my/public/msb/1.3?year=2026"   # Monthly Statistical Bulletin table 1.3
j = requests.get(u, headers=H, timeout=30).json()
print(pd.DataFrame(j["data"]).tail())
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Reserves in months of imports is the readable ratio; BNM publishes it in the same table.

## Licence of the data

Free to use with attribution to Bank Negara Malaysia.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/bnm/)
