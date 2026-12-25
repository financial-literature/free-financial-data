# US Treasury data

The daily par yield curve as a CSV, and the debt, interest and auction tables behind it.

- **Published by:** US Department of the Treasury
- **Site:** <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/>
- **Documentation:** <https://fiscaldata.treasury.gov/api-documentation/>
- **Covers:** United States; rates, macro
- **History from:** 1990
- **Cost and limits:** No key · no published limit; FiscalData paginates at 10,000 rows
- **Key:** no
- **Formats:** csv, json, xml
- **Last check:** code ran, 2026-12-19

## When to use it

When you need every maturity of the Treasury curve on one date (the daily CSV has 1-month to 30-year), or the fiscal side — debt outstanding, average interest rates, auction results — which FRED carries only partly.

**Not for:** Corporate or foreign yields (FRED, ECB), intraday bond prices, anything before 1990 (FRED's DGS series go back to 1962).

## Before you trust the number

**Units.** Par yields in percent, semi-annual compounding, on US business days. FiscalData rates are percent; debt is in dollars.

**Revisions.** Yields are not revised. FiscalData tables are updated on their own schedules (daily to monthly), stated per table.

**Traps**

- The 1½-month and 4-month columns were added later and are blank before their start dates.
- The CSV URL takes one year at a time — loop years for history.
- Par yields are not zero-coupon yields; do not use them as discount factors without bootstrapping.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `daily_treasury_yield_curve · 10 Yr` | Where is the 10-year yield today? | United States |
| `daily_treasury_yield_curve · 2 Yr` | Where is the 2-year yield today? | United States |
| `daily_treasury_yield_curve · 3 Mo` | What is the bill rate? | United States |
| `avg_interest_rates` | What does the government pay on its debt? | United States |
| `debt_to_penny` | How big is the debt today? | United States |

## Code

### Today's whole yield curve

File: [`recipes/treasury_today_s_whole_yield_curve.py`](../recipes/treasury_today_s_whole_yield_curve.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# every maturity, every business day this year
import pandas as pd
u = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all"
     "?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv")
df = pd.read_csv(u, index_col="Date", parse_dates=True).sort_index()
print(df.iloc[-1].dropna())      # the latest curve, 1 Mo → 30 Yr
```

**Google Sheets:** =IMPORTDATA("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv")

**How to read it:** Read the shape, not one point: a 3-month yield above the 10-year is the inversion the recession models use; the 2s10s is the one the news quotes.

### Average interest rate on the debt (FiscalData)

File: [`recipes/treasury_average_interest_rate_on_the_debt_fiscaldata.py`](../recipes/treasury_average_interest_rate_on_the_debt_fiscaldata.py). Not part of our weekly check. Try it before you rely on it.

```python
# what the Treasury pays, by security type, monthly
import requests, pandas as pd
u = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates"
     "?filter=security_desc:eq:Total%20Marketable&sort=-record_date&page[size]=24")
df = pd.DataFrame(requests.get(u, timeout=60).json()["data"])
print(df[["record_date", "security_desc", "avg_interest_rate_amt"]].head(12))
```

**Google Sheets:** No native JSON import — add &format=csv to the URL and use =IMPORTDATA(...).

**How to read it:** The average rate moves slowly because old debt rolls off gradually; the gap between it and today's 10-year yield is the refinancing pressure still to come.

### Debt to the penny

File: [`recipes/treasury_debt_to_the_penny.py`](../recipes/treasury_debt_to_the_penny.py). Not part of our weekly check. Try it before you rely on it.

```python
# total public debt outstanding, daily
import requests, pandas as pd
u = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny"
     "?sort=-record_date&page[size]=10")
df = pd.DataFrame(requests.get(u, timeout=60).json()["data"])
print(df[["record_date", "tot_pub_debt_out_amt"]])
```

**Google Sheets:** Append &format=csv and =IMPORTDATA(...).

**How to read it:** Dollars, not billions — divide by 1e12 for trillions. The series jumps on settlement days; use month-ends for a clean chart.

## Licence of the data

US government work, public domain.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/treasury/)
