# Kenneth French Data Library

The Fama–French factors and portfolios since 1926 — the academic benchmark for 'did this strategy beat the market'.

- **Published by:** Dartmouth (Kenneth R. French)
- **Site:** <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html>
- **Documentation:** <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html>
- **Covers:** United States, global; equities, factors
- **History from:** 1926
- **Cost and limits:** No key · static zipped CSVs
- **Key:** no
- **Formats:** csv, zip
- **Last check:** code ran, 2026-12-19

## When to use it

When you want to explain a return rather than just report it — the market premium, size, value, profitability, investment and momentum factors, or industry and characteristic-sorted portfolios — with the longest clean history anywhere.

**Not for:** Individual stock prices, anything current-month (the library updates with a lag of weeks), non-equity assets.

## Before you trust the number

**Units.** Monthly and daily returns in percent (not decimals). RF is the one-month Treasury bill; Mkt-RF is the market's excess return.

**Revisions.** Recent months are revised as CRSP data finalise; the deep history is stable.

**Traps**

- Each CSV has a description block at the top and an annual block at the bottom, with Windows line endings — normalise them and read up to the first blank line.
- Dates are YYYYMM integers for monthly files.
- Returns are in percent; divide by 100 before compounding.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `F-F_Research_Data_Factors` | Market, size and value factors since 1926 | United States |
| `F-F_Momentum_Factor` | The momentum factor | United States |
| `F-F_Research_Data_5_Factors_2x3` | The five-factor model | United States |
| `12_Industry_Portfolios` | Sector returns since 1926 | United States |

## Code

### The three factors, monthly, since 1926

File: [`recipes/french_the_three_factors_monthly_since_1926.py`](../recipes/french_the_three_factors_monthly_since_1926.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import pandas as pd, io, zipfile, requests
u = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"
z = zipfile.ZipFile(io.BytesIO(requests.get(u, timeout=60).content))
text = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
block = text.split("\n\n")[1]                      # the monthly block after the description
df = pd.read_csv(io.StringIO(block), index_col=0)
df.index = pd.to_datetime(df.index.astype(str), format="%Y%m")
print(df.tail())
```

**Google Sheets:** Import the CSV after trimming the blocks.

**How to read it:** Mkt-RF is the equity premium in percent per month; the long-run average is about 0.6% a month — half a percent either side is noise.

### Momentum, added

File: [`recipes/french_momentum_added.py`](../recipes/french_momentum_added.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd, io, zipfile, requests
def ff(name):
    z = zipfile.ZipFile(io.BytesIO(requests.get(f"https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{name}_CSV.zip", timeout=60).content))
    t = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
    d = pd.read_csv(io.StringIO(t.split("\n\n")[1]), index_col=0)
    d.index = pd.to_datetime(d.index.astype(str).str.strip(), format="%Y%m"); return d
df = ff("F-F_Research_Data_Factors").join(ff("F-F_Momentum_Factor"), how="inner")
print(df.tail())
```

**Google Sheets:** Two imports, joined by VLOOKUP.

**How to read it:** Momentum crashes (2009) show up as a −30% month — the strategy's known failure mode.

### Industry portfolios

File: [`recipes/french_industry_portfolios.py`](../recipes/french_industry_portfolios.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd, io, zipfile, requests
u = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/12_Industry_Portfolios_CSV.zip"
z = zipfile.ZipFile(io.BytesIO(requests.get(u, timeout=60).content))
t = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
df = pd.read_csv(io.StringIO(t.split("\n\n")[1]), index_col=0)
print(df.tail())
```

**Google Sheets:** Import after trimming.

**How to read it:** Value-weighted returns in percent; the first block is value-weighted, the second equal-weighted.

## Licence of the data

Copyright Eugene F. Fama and Kenneth R. French; the library page states no terms of reuse, so ask before republishing.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/french/)
