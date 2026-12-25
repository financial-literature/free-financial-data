# BEA API

GDP, PCE and personal income from the agency that compiles the national accounts.

- **Published by:** US Bureau of Economic Analysis
- **Site:** <https://apps.bea.gov/api/>
- **Documentation:** <https://apps.bea.gov/api/_pdf/bea_web_service_api_user_guide.pdf>
- **Covers:** United States; macro, prices
- **History from:** 1947
- **Cost and limits:** Free key · 100 requests/min, 100 MB/min
- **Key:** Register an email at apps.bea.gov/api/signup/ — the key arrives by mail within minutes.
- **Formats:** json, xml, csv
- **Last check:** needs your own key, 2026-12-19

## When to use it

When the question is about the national accounts themselves — GDP and its components, PCE prices, personal income and saving — and you want the table BEA publishes rather than a single headline mirrored elsewhere.

**Not for:** Anything outside the national accounts; quick single-series pulls (FRED has GDPC1 and PCEPI with no key).

## Before you trust the number

**Units.** Growth rates are seasonally adjusted annualised rates (SAAR): a quarter's change compounded to a year. Levels are chained 2017 dollars for real series.

**Revisions.** Three estimates per quarter (advance, second, third) then annual and comprehensive revisions; the 'advance' print is the one markets trade on and the least reliable.

**Traps**

- Line numbers, not names, identify series inside a table — T10101 line 1 is real GDP.
- Frequency Q returns quarters as 2026Q2; parse before sorting.
- PCE and CPI weight shelter differently; PCE inflation runs about half a point below CPI.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `T10101 line 1` | Is the US economy growing? (real GDP, SAAR) | United States |
| `T20804 line 1 / 25` | What is PCE inflation, headline and core? | United States |
| `T20100 line 35` | Are households saving or spending down? | United States |

## Code

### Real GDP growth by quarter (SAAR)

File: [`recipes/bea_real_gdp_growth_by_quarter_saar.py`](../recipes/bea_real_gdp_growth_by_quarter_saar.py). Not part of our weekly check. Try it before you rely on it.

```python
# T10101 line 1 = real GDP, percent change from preceding period, annualised
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T10101&Frequency=Q&Year=ALL&ResultFormat=JSON")
rows = requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"]
df = pd.DataFrame(rows)
gdp = df[df.LineNumber == "1"].set_index("TimePeriod")["DataValue"].astype(float)
print(gdp.tail(8))
```

**Google Sheets:** Download the interactive table as CSV and File → Import.

**How to read it:** Each value is an annualised quarterly growth rate. Two negative quarters is a rule of thumb, not the NBER's definition of recession.

### PCE price index, the Fed's gauge

File: [`recipes/bea_pce_price_index_the_fed_s_gauge.py`](../recipes/bea_pce_price_index_the_fed_s_gauge.py). Not part of our weekly check. Try it before you rely on it.

```python
# T20804 = PCE price indexes, monthly; line 1 headline, line 25 core (ex food and energy)
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T20804&Frequency=M&Year=ALL&ResultFormat=JSON")
df = pd.DataFrame(requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"])
pce = df[df.LineNumber == "1"].set_index("TimePeriod")["DataValue"].astype(float)
pce.index = pd.to_datetime(pce.index, format="%YM%m")
print((pce.pct_change(12) * 100).dropna().tail(6).round(2))
```

**Google Sheets:** Import the downloaded CSV; add a 12-row percent change column.

**How to read it:** Core PCE (line 25) is the series the Fed's 2% target refers to. It is released at the end of the month, about two weeks after CPI.

### Personal saving rate

File: [`recipes/bea_personal_saving_rate.py`](../recipes/bea_personal_saving_rate.py). Not part of our weekly check. Try it before you rely on it.

```python
# T20100 line 35 = personal saving as a percent of disposable income
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T20100&Frequency=M&Year=ALL&ResultFormat=JSON")
df = pd.DataFrame(requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"])
save = df[df.LineDescription.str.contains("Personal saving as a percentage", na=False)].set_index("TimePeriod")["DataValue"].astype(float)
print(save.tail(6))
```

**Google Sheets:** Import the downloaded CSV.

**How to read it:** A falling saving rate with flat income means households are spending from savings — it flatters consumption for a while.

## Licence of the data

US government work, public domain. Cite BEA, the table and the vintage date.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/bea/)
