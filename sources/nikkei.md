# Nikkei Indexes

The Nikkei 225's daily closes from the index publisher, as a CSV.

- **Published by:** Nikkei Inc.
- **Site:** <https://indexes.nikkei.co.jp/en/nkave/>
- **Documentation:** <https://indexes.nikkei.co.jp/en/nkave/archives/data>
- **Covers:** Japan; equities
- **History from:** 1949
- **Cost and limits:** No key · recent daily CSV; longer history by year from the archive page
- **Key:** no
- **Formats:** csv, browser
- **Last check:** code ran, 2026-12-19

## When to use it

When the question is the Nikkei 225 itself — closes, the index's published PER and dividend yield — and you want the publisher's numbers rather than a vendor's mirror.

**Not for:** Constituent prices (a market-data API), TOPIX (JPX), intraday data, anything you intend to republish.

## Before you trust the number

**Units.** Index points; the CSV has Date, Close, Open, High, Low. The valuation page gives PER and dividend yield for the index.

**Revisions.** Not revised.

**Traps**

- The daily CSV covers recent years only; earlier years are separate files on the archive page.
- Dates are YYYY/MM/DD strings — parse them.
- The Nikkei 225 is price-weighted (like the Dow); high-priced stocks dominate.
- The site refuses generic script user-agents (Cloudflare error 1010); send one that names you.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `nikkei_stock_average_daily_en` | Where is the Nikkei 225? | Japan |
| `Nikkei 225 PER` | Is the Nikkei expensive? (index PER) | Japan |

## Code

### Nikkei 225 daily closes

File: [`recipes/nikkei_nikkei_225_daily_closes.py`](../recipes/nikkei_nikkei_225_daily_closes.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# the publisher's daily CSV; identify yourself — generic script user-agents are refused (Cloudflare 1010)
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, errors="coerce")
s = df.dropna(subset=["date"]).set_index("date")["Close"].astype(float)
print(s.tail())
```

**Google Sheets:** =IMPORTDATA("https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv")

**How to read it:** The last row of the file is a note line — drop rows without a parseable date.

### Year-on-year return in yen and in dollars

File: [`recipes/nikkei_year_on_year_return_in_yen_and_in_dollars.py`](../recipes/nikkei_year_on_year_return_in_yen_and_in_dollars.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
nk = pd.read_csv(io.StringIO(requests.get("https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv", headers=H, timeout=30).text))
nk = nk.rename(columns={nk.columns[0]: "date"}); nk["date"] = pd.to_datetime(nk.date, errors="coerce")
nk = nk.dropna(subset=["date"]).set_index("date")["Close"].astype(float)
jpy = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS", index_col="observation_date", parse_dates=True, na_values=".")["DEXJPUS"]
usd = (nk / jpy).dropna()
print(pd.DataFrame({"yen": nk.pct_change(250), "usd": usd.pct_change(250)}).dropna().tail(3).round(3))
```

**Google Sheets:** Two IMPORTDATA calls and a VLOOKUP.

**How to read it:** A yen-denominated rally with a falling yen can be flat in dollars — the 2023–24 story.

### Archive years

File: [`recipes/nikkei_archive_years.py`](../recipes/nikkei_archive_years.py). Not part of our weekly check. Try it before you rely on it.

```python
# the archive page lists yearly files; read one year
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv"   # recent; older years from the archive page
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
print(len(df), "rows")
```

**Google Sheets:** Import the downloaded files.

**How to read it:** Splice yearly files on the date; there are no gaps between them.

## Licence of the data

Nikkei's terms allow personal use; republishing index values requires a licence from Nikkei.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/nikkei/)
