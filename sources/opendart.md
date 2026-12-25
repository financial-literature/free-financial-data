# OpenDART

Korean company filings and financial statements — the EDGAR of Korea, with a free key.

- **Published by:** Financial Supervisory Service (Korea)
- **Site:** <https://opendart.fss.or.kr/>
- **Documentation:** <https://opendart.fss.or.kr/guide/main.do>
- **Covers:** Korea; fundamentals, filings
- **History from:** 2015
- **Cost and limits:** Free key · 20,000 calls/day
- **Key:** Register at opendart.fss.or.kr (Korean interface; email confirmation). The key is 40 characters.
- **Formats:** json, xml, zip
- **Last check:** needs your own key, 2026-12-19

## When to use it

When you need Korean fundamentals as filed — the income statement and balance sheet from the periodic report — or the disclosure list itself (capital increases, large shareholder changes, treasury stock). It is the only free source for these.

**Not for:** Prices (KRX or a market-data API), monetary data (BOK ECOS), companies outside Korea (EDGAR, EDINET).

## Before you trust the number

**Units.** Korean won, usually in full (not thousands); check 'currency' and 'unit' in the response. Fiscal years mostly end in December.

**Revisions.** Corrections are filed as new disclosures; the original stays in the list.

**Traps**

- Company codes (corp_code, 8 digits) are not the stock ticker — download the corp-code zip once and map.
- Financial statement endpoints take a report code (11011 = annual, 11012 = half-year, 11013 = Q1, 11014 = Q3).
- Labels are Korean; the account ids (account_id) follow K-IFRS tags.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `fnlttSinglAcntAll` | What did the company report? (full statements) | Korea |
| `list` | What has the company disclosed? | Korea |
| `majorstock` | Who are the large shareholders? | Korea |

## Code

### A company's annual income statement

File: [`recipes/opendart_a_company_s_annual_income_statement.py`](../recipes/opendart_a_company_s_annual_income_statement.py). Not part of our weekly check. Try it before you rely on it.

```python
# Samsung Electronics (corp_code 00126380), FY2025 annual report, consolidated
import requests, pandas as pd
KEY = "YOUR_DART_KEY"
u = ("https://opendart.fss.or.kr/api/fnlttSinglAcntAll.json?crtfc_key=" + KEY +
     "&corp_code=00126380&bsns_year=2025&reprt_code=11011&fs_div=CFS")
df = pd.DataFrame(requests.get(u, timeout=60).json()["list"])
print(df[df.sj_div == "IS"][["account_nm", "thstrm_amount"]].head(12))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** thstrm = this term, frmtrm = previous term; amounts are won in full.

### This month's disclosures for one company

File: [`recipes/opendart_this_month_s_disclosures_for_one_company.py`](../recipes/opendart_this_month_s_disclosures_for_one_company.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
KEY = "YOUR_DART_KEY"
u = ("https://opendart.fss.or.kr/api/list.json?crtfc_key=" + KEY +
     "&corp_code=00126380&bgn_de=20260801&end_de=20260908&page_count=100")
df = pd.DataFrame(requests.get(u, timeout=60).json()["list"])
print(df[["rcept_dt", "report_nm", "flr_nm"]])
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Report names are Korean; the ones that move prices are 유상증자 (rights issue), 자기주식 (treasury stock) and 최대주주 변경 (change of largest shareholder).

### The corp-code map, once

File: [`recipes/opendart_the_corp_code_map_once.py`](../recipes/opendart_the_corp_code_map_once.py). Not part of our weekly check. Try it before you rely on it.

```python
# download the corp-code zip and build a ticker → corp_code table
import requests, zipfile, io, xml.etree.ElementTree as ET, pandas as pd
KEY = "YOUR_DART_KEY"
z = zipfile.ZipFile(io.BytesIO(requests.get("https://opendart.fss.or.kr/api/corpCode.xml?crtfc_key=" + KEY, timeout=120).content))
root = ET.fromstring(z.read(z.namelist()[0]))
df = pd.DataFrame([{c.tag: c.text for c in el} for el in root.findall("list")])
print(df[df.stock_code.str.strip() != ""].head())
```

**Google Sheets:** Use the Python recipe once and keep the CSV.

**How to read it:** Only rows with a stock_code are listed companies; the rest are unlisted filers.

## Licence of the data

Public disclosure data; free to use with attribution to DART/FSS.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/opendart/)
