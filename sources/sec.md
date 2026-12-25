# SEC EDGAR APIs

Fundamentals as filed, every filing's index, and insider trades — from the regulator, not a reseller.

- **Published by:** US Securities and Exchange Commission
- **Site:** <https://www.sec.gov/search-filings/edgar-application-programming-interfaces>
- **Documentation:** <https://www.sec.gov/search-filings/edgar-application-programming-interfaces>
- **Covers:** United States; fundamentals, filings
- **History from:** 2009
- **Cost and limits:** No key · 10 requests/second, declared User-Agent required
- **Key:** No key, but every request must carry a User-Agent with a name and contact email or EDGAR blocks it.
- **Formats:** json, xbrl, html
- **Last check:** code ran, 2026-12-19

## When to use it

When a number has to be the one in the filing — revenue, net income, shares outstanding — or you want the list of everything a company has filed. companyfacts gives the whole XBRL history of one company in one call; frames gives one metric across every filer for one period.

**Not for:** Prices, ratios or screens (a data vendor computes those), non-US companies (EDINET for Japan, OpenDART for Korea), anything before XBRL (2009).

## Before you trust the number

**Units.** XBRL values in the filing's units (USD, shares, pure). Each fact carries the period it covers — a 10-K revenue fact is a fiscal year, a 10-Q fact is a quarter or year-to-date.

**Revisions.** Restated numbers appear as new facts with a later filing date; the original fact stays. Filter on 'form' and 'fy' to avoid double-counting.

**Traps**

- The same concept appears under several tags (Revenues, RevenueFromContractWithCustomerExcludingAssessedTax); pick per company.
- Duration facts overlap: year-to-date Q3 includes Q1 and Q2 — use the 'frame' field (CY2024Q3) to get clean quarters.
- CIKs are ten digits, zero-padded, in the URL.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `companyfacts` | What did the company report, by year and quarter? | United States |
| `frames` | One metric across all filers for one period | United States |
| `submissions` | What has the company filed? | United States |
| `Form 4` | Are insiders buying or selling? | United States |

## Code

### A company's revenue history, as filed

File: [`recipes/sec_a_company_s_revenue_history_as_filed.py`](../recipes/sec_a_company_s_revenue_history_as_filed.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# Apple: annual revenue from the XBRL facts (CIK 320193). Declare who you are or EDGAR refuses.
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json", headers=H, timeout=60).json()
facts = j["facts"]["us-gaap"]["RevenueFromContractWithCustomerExcludingAssessedTax"]["units"]["USD"]
df = pd.DataFrame(facts)
fy = df[(df.form == "10-K") & (df.fp == "FY") & df.frame.notna() & ~df.frame.str.contains("Q", na=False)]
print(fy[["fy", "end", "val", "frame"]].drop_duplicates("frame").tail(6))
```

**Google Sheets:** Use the Python recipe; export to CSV.

**How to read it:** The 'frame' field (CY2024) is the clean fiscal-year tag; without it, year-to-date and restated facts double-count.

### One metric across every filer (frames)

File: [`recipes/sec_one_metric_across_every_filer_frames.py`](../recipes/sec_one_metric_across_every_filer_frames.py). Not part of our weekly check. Try it before you rely on it.

```python
# every company that reported Revenues for calendar 2024
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2024.json", headers=H, timeout=60).json()
df = pd.DataFrame(j["data"]).sort_values("val", ascending=False)
print(df[["entityName", "val", "end"]].head(10))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Companies tag revenue under different concepts; a filer missing here may be under RevenueFromContractWithCustomerExcludingAssessedTax.

### Insider trades: the Form 4 list

File: [`recipes/sec_insider_trades_the_form_4_list.py`](../recipes/sec_insider_trades_the_form_4_list.py). Not part of our weekly check. Try it before you rely on it.

```python
# every Form 4 a company filed, newest first, from the submissions index
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/submissions/CIK0000320193.json", headers=H, timeout=60).json()
f = pd.DataFrame(j["filings"]["recent"])
form4 = f[f.form == "4"][["filingDate", "accessionNumber", "primaryDocument"]]
print(form4.head(10))
# open one: https://www.sec.gov/Archives/edgar/data/320193/<accessionNumber without dashes>/<primaryDocument>
```

**Google Sheets:** Export from Full-Text Search and import.

**How to read it:** A sale under a 10b5-1 plan (marked on the form) was scheduled months earlier — it says nothing about today's view.

## Licence of the data

US government work, public domain; filings are public records.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/sec/)
