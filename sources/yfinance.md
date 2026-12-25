# yfinance

The notebook favourite: one line for a ticker's history or option chain — unofficial, throttled, and not for jobs.

- **Published by:** Community (unofficial Yahoo Finance)
- **Site:** <https://github.com/ranaroussi/yfinance>
- **Documentation:** <https://ranaroussi.github.io/yfinance/>
- **Covers:** global; equities, options, fx, crypto, indices
- **History from:** varies
- **Cost and limits:** No key · Yahoo throttles (429) aggressively; no service level
- **Key:** no
- **Formats:** python
- **Last check:** site answers, 2026-12-19

## When to use it

In a notebook, for a quick look: a ticker's history, its option chain, a few fundamentals — where being throttled or broken next week is an inconvenience, not an incident.

**Not for:** Anything unattended or repeated (it 429s within minutes from a bare loop and breaks whenever Yahoo changes a page), anything commercial, anything you will redistribute.

## Before you trust the number

**Units.** Prices in the listing currency; 'Adj Close' includes dividends and splits. Intervals below daily are limited to recent history (1-minute: 7 days).

**Revisions.** Whatever Yahoo shows today.

**Traps**

- Bare loops get 429 Too Many Requests; use requests_cache and a delay, and expect it to break.
- The library's column names and behaviour change between versions (auto_adjust default flipped in 2025).
- Symbols are Yahoo's: 005930.KS for Samsung, ^KS11 for the KOSPI.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `download(ticker)` | A ticker's daily history | global |
| `Ticker.option_chain` | An option chain by expiry | United States |
| `download(^KS11)` | An index quickly | global |
| `Ticker.info` | A few fundamentals quickly | global |

## Code

### One ticker's history

File: [`recipes/yfinance_one_ticker_s_history.py`](../recipes/yfinance_one_ticker_s_history.py). Not part of our weekly check. Try it before you rely on it.

```python
# pip install yfinance requests_cache
import yfinance as yf
import requests_cache
session = requests_cache.CachedSession("yf.cache", expire_after=3600)
df = yf.download("AAPL", period="1y", auto_adjust=True, session=session, progress=False)
print(df.tail())
```

**Google Sheets:** Not applicable; Sheets has GOOGLEFINANCE() for a quick quote.

**How to read it:** auto_adjust=True folds dividends and splits into Close; check the flag before comparing with another source.

### An option chain

File: [`recipes/yfinance_an_option_chain.py`](../recipes/yfinance_an_option_chain.py). Not part of our weekly check. Try it before you rely on it.

```python
import yfinance as yf
t = yf.Ticker("AAPL")
exp = t.options[0]
chain = t.option_chain(exp)
print(exp); print(chain.calls[["strike", "lastPrice", "impliedVolatility", "openInterest"]].head())
```

**Google Sheets:** Not applicable.

**How to read it:** Implied volatility is Yahoo's own calculation from the last price; stale strikes show absurd values.

### What to use instead for a job

File: [`recipes/yfinance_what_to_use_instead_for_a_job.py`](../recipes/yfinance_what_to_use_instead_for_a_job.py). Not part of our weekly check. Try it before you rely on it.

```python
# the same daily bars from a source with terms: Twelve Data (free tier) — see its card
import requests, pandas as pd
u = "https://api.twelvedata.com/time_series?symbol=AAPL&interval=1day&outputsize=30&apikey=demo"
df = pd.DataFrame(requests.get(u, timeout=30).json()["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
```

**Google Sheets:** Use a licensed source's CSV endpoint.

**How to read it:** Same numbers, a licence and a rate limit you can plan for.

## Licence of the data

Yahoo's terms prohibit automated and commercial use of its data; yfinance is a community scraper with no licence to grant. A notebook, not a product.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/yfinance/)
