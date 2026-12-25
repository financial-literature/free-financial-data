# Stooq

For scripted prices use a source with published terms: Twelve Data, EODHD or Tiingo. Stooq's decades of daily closes now come by hand, after a 4-character code on its page.

- **Published by:** Stooq (Poland)
- **Site:** <https://stooq.com/>
- **Documentation:** <https://stooq.com/db/h/>
- **Covers:** global; equities, indices, fx, commodities
- **History from:** 1970s
- **Cost and limits:** Free, by hand · since about March 2026 the CSV URL answers 'Access denied' until you type a 4-character code on Stooq's page. Stooq also offers a free key for scripts; this card does not vouch for it, so do not build a job on it.
- **Key:** By hand: type the 4-character image code on the symbol's Historical data page and download the file. For scripts Stooq issues a free key on its historical-data page (stooq.com/q/d/?s=spy.us&get_apikey), as pandas-datareader users reported in April 2026; this card does not vouch for it.
- **Formats:** csv
- **Last check:** had a problem, 2026-12-19

## When to use it

When you need a long daily price history for a chart or a notebook and are happy to download the file by hand: S&P 500 (^spx), Nikkei (^nkx), KOSPI (^kospi), DAX (^dax), USD/KRW (usdkrw), gold (xauusd), plus US and Polish stocks.

**Not for:** Anything that runs unattended: use a source with published terms (Twelve Data, EODHD, Tiingo). Also not for intraday data, fundamentals, or anything you will redistribute.

## Before you trust the number

**Units.** Prices in the instrument's currency; indices in points. Columns: Date, Open, High, Low, Close, Volume.

**Revisions.** Not revised; occasional gaps on holidays.

**Traps**

- Since about March 2026 the CSV URL no longer serves data to a plain request: a script gets a browser-check page, and a browser on Stooq's own site gets 'Access denied' until it passes a 4-character image code (our check, 29 Nov 2026; first reported in https://github.com/pydata/pandas-datareader/issues/1012). Stooq's key for scripts is not vouched for here.
- Old code (pandas-datareader's 'stooq' reader, pd.read_csv on the URL) now fails with a parser error, because the reply is a web page. Check that the first column is 'Date' before trusting the frame.
- Symbols use suffixes (.us for US stocks) and '^' for indices (URL-encode it as %5E).
- Volume is often blank for indices and FX.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `^spx` | Where is the S&P 500? | United States |
| `^nkx` | Where is the Nikkei 225? | Japan |
| `^kospi` | Where is the KOSPI? | Korea |
| `^dax` | Where is the DAX? | Germany |
| `usdkrw` | Won per dollar, daily | Korea |
| `xauusd` | Where is gold? | global |
| `spy.us` | Daily OHLC for a US ticker | United States |

## Code

### S&P 500 daily closes since 1990

File: [`recipes/stooq_s_p_500_daily_closes_since_1990.py`](../recipes/stooq_s_p_500_daily_closes_since_1990.py). Not part of our weekly check. Try it before you rely on it.

```python
# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
df = pd.read_csv("spx_d.csv")                # the file you downloaded for ^spx
assert "Date" in df.columns, "this is a web page, not data: download it again by hand"
s = df.set_index(pd.to_datetime(df.Date))["Close"]
print(s["1990":].tail())
```

**Google Sheets:** IMPORTDATA no longer works (Stooq answers a web page); download the CSV by hand and File → Import.

**How to read it:** Price only — no dividends. For total return use a total-return index or a data vendor.

### USD/KRW next to the KOSPI

File: [`recipes/stooq_usd_krw_next_to_the_kospi.py`](../recipes/stooq_usd_krw_next_to_the_kospi.py). Not part of our weekly check. Try it before you rely on it.

```python
# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
def stooq_file(path):
    d = pd.read_csv(path)
    assert "Date" in d.columns, "web page, not data"
    return d.set_index(pd.to_datetime(d.Date))["Close"]
df = pd.DataFrame({"kospi": stooq_file("kospi_d.csv"), "usdkrw": stooq_file("usdkrw_d.csv")}).dropna()
print(df.tail())
```

**Google Sheets:** Two imported CSVs and a VLOOKUP.

**How to read it:** Won per dollar rising while the KOSPI falls is the foreign-outflow pattern; both rising is the rarer one.

### Gold in dollars, weekly

File: [`recipes/stooq_gold_in_dollars_weekly.py`](../recipes/stooq_gold_in_dollars_weekly.py). Not part of our weekly check. Try it before you rely on it.

```python
# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
d = pd.read_csv("xauusd_w.csv")               # downloaded with Interval: Weekly
assert "Date" in d.columns
print(d.set_index(pd.to_datetime(d.Date))["Close"].tail())
```

**Google Sheets:** Import the weekly CSV by hand.

**How to read it:** Spot gold in dollars per ounce; put it beside FRED's real 10-year yield (DFII10) — they move inversely more often than not.

## Licence of the data

No licence is published. Hobbyist-grade: fine for a notebook or a chart, not for a product or redistribution.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/stooq/)
