# Shiller long-run data

Stock prices, dividends, earnings, CPI and long rates since 1871 — the CAPE's home.

- **Published by:** Yale (Robert J. Shiller)
- **Site:** <http://www.econ.yale.edu/~shiller/data.htm>
- **Documentation:** <http://www.econ.yale.edu/~shiller/data.htm>
- **Covers:** United States; equities, valuation, rates, prices
- **History from:** 1871
- **Cost and limits:** No key · one Excel file
- **Key:** no
- **Formats:** xls
- **Last check:** site answers, 2026-12-19

## When to use it

When the question is valuation over decades rather than years — the cyclically adjusted price–earnings ratio, real prices and real dividends, the long rate — and you need the one series that goes back before the Fed existed.

**Not for:** Anything current-month (the file updates irregularly), daily data, non-US markets, earnings by company.

## Before you trust the number

**Units.** Monthly averages of daily closes for prices; earnings and dividends are trailing twelve months, interpolated; CAPE is price over the 10-year average of real earnings.

**Revisions.** Recent months change as earnings finalise; the history is stable.

**Traps**

- The Data sheet has eight header rows; the date column is a decimal (1871.01 = January).
- Prices are monthly averages, not month-end closes.
- CAPE uses reported (GAAP) earnings; the 'total return CAPE' is a separate column.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `ie_data · CAPE` | Is the market expensive by long-run standards? | United States |
| `ie_data · P, D, E` | Real prices, dividends and earnings since 1871 | United States |
| `ie_data · GS10` | The long rate since 1871 | United States |
| `ie_data · CPI` | US CPI since 1871 | United States |

## Code

### CAPE since 1881

File: [`recipes/shiller_cape_since_1881.py`](../recipes/shiller_cape_since_1881.py). Not part of our weekly check. Try it before you rely on it.

```python
# pip install xlrd  (needed for .xls)
import pandas as pd
u = "http://www.econ.yale.edu/~shiller/data/ie_data.xls"
df = pd.read_excel(u, sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[12]: "CAPE"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()]
df["year"] = df.date.astype(float)
print(df[["year", "CAPE"]].dropna().tail())
```

**Google Sheets:** Import the xls; CAPE is column M of the Data sheet.

**How to read it:** CAPE above 30 has happened three times: 1929, 2000 and the 2020s. It says little about the next year and a lot about the next ten.

### Real total return, a century

File: [`recipes/shiller_real_total_return_a_century.py`](../recipes/shiller_real_total_return_a_century.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
df = pd.read_excel("http://www.econ.yale.edu/~shiller/data/ie_data.xls", sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[1]: "P", df.columns[2]: "D", df.columns[4]: "CPI"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()].astype({"P": float, "D": float, "CPI": float})
real_p = df.P / df.CPI * df.CPI.iloc[-1]
print(real_p.iloc[[0, -1]])
```

**Google Sheets:** Same helper column after import.

**How to read it:** Real price only; adding reinvested dividends (column C) roughly doubles the long-run growth rate.

### The long rate since 1871

File: [`recipes/shiller_the_long_rate_since_1871.py`](../recipes/shiller_the_long_rate_since_1871.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
df = pd.read_excel("http://www.econ.yale.edu/~shiller/data/ie_data.xls", sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[5]: "GS10"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()]
print(df[["date", "GS10"]].tail())
```

**Google Sheets:** Column F after import.

**How to read it:** Nominal 10-year yield; subtract the CPI's 12-month change for the real rate readers argue about.

## Licence of the data

No terms are published on the page; credit Robert Shiller and ask before republishing.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/shiller/)
