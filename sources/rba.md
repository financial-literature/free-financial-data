# RBA statistical tables

Australia's cash rate, yields and exchange rates as stable CSV tables.

- **Published by:** Reserve Bank of Australia
- **Site:** <https://www.rba.gov.au/statistics/tables/>
- **Documentation:** <https://www.rba.gov.au/statistics/tables/>
- **Covers:** Australia; rates, fx, macro
- **History from:** 1990
- **Cost and limits:** No key · static CSVs; a declared User-Agent is required
- **Key:** No key, but scripts must send an identifying User-Agent — a generic browser string from a script is refused.
- **Formats:** csv, xlsx
- **Last check:** code ran, 2026-12-19

## When to use it

For Australian rates and FX from the source — the cash rate target (F1.1), yields (F2), exchange rates (F11) — each a CSV whose URL never changes.

**Not for:** Australian CPI, GDP and jobs (the Australian Bureau of Statistics), ASX prices, anything intraday.

## Before you trust the number

**Units.** Rates in percent; AUD/USD in US dollars per Australian dollar (note the direction); TWI as an index.

**Revisions.** Not revised.

**Traps**

- Ten metadata rows above the data; the row starting 'Series ID' is the header. Daily tables (F1, F2) use DD-Mon-YYYY dates; monthly tables (F1.1, F11.1) use DD/MM/YYYY.
- AUD/USD is quoted as USD per AUD — the opposite direction from most Asian currencies.
- A generic scripted User-Agent gets 403; a declared one is accepted.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `F1 · FIRMMCRTD` | What is the RBA cash rate? | Australia |
| `F11.1 · FXRUSD` | Where is AUD/USD? | Australia |
| `F2 · FCMYGBAG10D` | Where is the 10-year Australian yield? | Australia |
| `F2 · FCMYGBAG2D` | Where is the 2-year Australian yield? | Australia |

## Code

### The cash rate target, daily

File: [`recipes/rba_the_cash_rate_target_daily.py`](../recipes/rba_the_cash_rate_target_daily.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# table F1: money market rates, daily. Declare who you are; a generic scripted UA is refused.
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
r = requests.get("https://www.rba.gov.au/statistics/tables/csv/f1-data.csv", headers=H, timeout=30)
df = pd.read_csv(io.StringIO(r.text), skiprows=10)
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, format="%d-%b-%Y")
print(df.set_index("date")["FIRMMCRTD"].dropna().drop_duplicates().tail(8))   # cash rate target, only the changes
```

**Google Sheets:** =IMPORTDATA("https://www.rba.gov.au/statistics/tables/csv/f1-data.csv")

**How to read it:** Eight decisions a year; compare with the ABS quarterly CPI (the RBA targets 2–3% over time).

### AUD/USD and the TWI

File: [`recipes/rba_aud_usd_and_the_twi.py`](../recipes/rba_aud_usd_and_the_twi.py). Not part of our weekly check. Try it before you rely on it.

```python
# table F11.1: exchange rates, monthly (dates are DD/MM/YYYY)
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
r = requests.get("https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv", headers=H, timeout=30)
df = pd.read_csv(io.StringIO(r.text), skiprows=10)
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, dayfirst=True)
print(df.set_index("date")[["FXRUSD", "FXRTWI"]].tail())
```

**Google Sheets:** =IMPORTDATA with f11.1-data.csv.

**How to read it:** USD per AUD. The TWI is the better measure of whether the currency is helping or hurting exporters.

### Government bond yields

File: [`recipes/rba_government_bond_yields.py`](../recipes/rba_government_bond_yields.py). Not part of our weekly check. Try it before you rely on it.

```python
# table F2: capital market yields, daily
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
r = requests.get("https://www.rba.gov.au/statistics/tables/csv/f2-data.csv", headers=H, timeout=30)
df = pd.read_csv(io.StringIO(r.text), skiprows=10)
df = df.rename(columns={df.columns[0]: "date"})
print(df.set_index("date")[["FCMYGBAG2D", "FCMYGBAG10D"]].dropna().tail())   # 2y and 10y
```

**Google Sheets:** =IMPORTDATA with f2-data.csv.

**How to read it:** Australian yields track US yields more than domestic policy on most days; the spread to Treasuries is the AUD story.

## Licence of the data

Creative Commons BY 4.0: free to use and redistribute with attribution to the RBA.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/rba/)
