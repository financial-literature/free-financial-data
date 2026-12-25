# Bank of England Database

Bank Rate since 1694, gilt yields, sterling and UK money and credit — as CSV by series code.

- **Published by:** Bank of England
- **Site:** <https://www.bankofengland.co.uk/boeapps/database/>
- **Documentation:** <https://www.bankofengland.co.uk/boeapps/database/help.asp>
- **Covers:** United Kingdom; rates, macro, fx, money
- **History from:** 1975
- **Cost and limits:** No key · CSV per query, browser export for bulk
- **Key:** no
- **Formats:** csv, browser
- **Last check:** code ran, 2026-12-19

## When to use it

For UK monetary and financial series — Bank Rate, the sterling ERI, gilt yields, mortgage rates, M4, lending — from the institution that sets or compiles them. The Interactive Database exports any series to CSV once you know its code.

**Not for:** UK CPI, GDP and jobs (the Office for National Statistics), intraday gilt prices, EU comparisons (ECB, Eurostat).

## Before you trust the number

**Units.** Rates in percent; ERI as an index (2005 = 100); money and credit in £ millions. Daily series are business days.

**Revisions.** Money and credit are revised monthly; rates are not.

**Traps**

- The CSV endpoint is /boeapps/iadb/fromshowcolumns.asp and needs every parameter (Datefrom, Dateto, SeriesCodes, CSVF, UsingCodes, VPD, VFD) — a missing one, or the /database/ path, returns the HTML page instead.
- Dates are DD/Mon/YYYY in the query and the output.
- Codes are opaque (IUDBEDR = Bank Rate); find them in the Interactive Database first.
- A generic script user-agent gets 403 from the CSV endpoint; send one that names you.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `IUDBEDR` | What is Bank Rate? | United Kingdom |
| `XUDLBK67` | Is sterling strong or weak? (effective rate) | United Kingdom |
| `IUDMNZC` | Where is the 10-year gilt yield? | United Kingdom |
| `LPMVWYR` | Is M4 money growing? | United Kingdom |
| `XUDLUSS` | Dollars per pound, daily | United Kingdom |

## Code

### Bank Rate history as CSV

File: [`recipes/boe_bank_rate_history_as_csv.py`](../recipes/boe_bank_rate_history_as_csv.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# official Bank Rate, daily (steps), since 2010
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2010&Dateto=now"
     "&SeriesCodes=IUDBEDR&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
s = df.set_index(pd.to_datetime(df.DATE, format="%d %b %Y"))["IUDBEDR"]
print(s.drop_duplicates().tail(8))    # only the changes
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** A step series: it only changes on MPC decision days (eight a year). The current level is the last row.

### Sterling effective exchange rate

File: [`recipes/boe_sterling_effective_exchange_rate.py`](../recipes/boe_sterling_effective_exchange_rate.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2015&Dateto=now"
     "&SeriesCodes=XUDLBK67&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
print(df.tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** An index against a basket, not a price. The 2016 drop and the 2022 low are the reference points.

### Browser export for bulk series

File: [`recipes/boe_browser_export_for_bulk_series.py`](../recipes/boe_browser_export_for_bulk_series.py). Not part of our weekly check. Try it before you rely on it.

```python
# after exporting from the Interactive Database (Excel/CSV), read the file
import pandas as pd
df = pd.read_csv("BoE-Database_export.csv", skiprows=0)
print(df.head())
```

**Google Sheets:** File → Import the downloaded CSV.

**How to read it:** The export includes a metadata block above the table; trim it before charting.

## Licence of the data

Open Government Licence v3: free to use and redistribute with attribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/boe/)
