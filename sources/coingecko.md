# CoinGecko API

Crypto prices, market caps and volumes for 15,000 coins — the free tier needs no key for basic calls.

- **Published by:** CoinGecko
- **Site:** <https://www.coingecko.com/en/api>
- **Documentation:** <https://docs.coingecko.com/reference/introduction>
- **Covers:** global; crypto
- **History from:** 2013
- **Cost and limits:** Public: ~30 calls/min, daily data · demo key: 10,000 calls/month · paid tiers above
- **Key:** No key for the public endpoints; a free 'demo' key (x-cg-demo-api-key header) raises the limit.
- **Formats:** json
- **Last check:** code ran, 2026-12-19

## When to use it

When you want crypto prices aggregated across exchanges — a daily series for one coin, the whole market's capitalisation, dominance — rather than one exchange's order book.

**Not for:** Intraday or tick data (an exchange API such as Binance), anything unattended at scale on the public tier, prices you will republish without a plan.

## Before you trust the number

**Units.** Prices in the vs_currency you ask for (usd, krw…); timestamps in Unix milliseconds; market_chart returns [timestamp, value] pairs.

**Revisions.** Aggregated prices can differ slightly from any single exchange and are occasionally backfilled.

**Traps**

- Coin ids are CoinGecko's own (bitcoin, ethereum), not tickers.
- Daily granularity is automatic for ranges over 90 days; shorter ranges return hourly.
- The public tier rate-limits per IP and returns 429 without warning.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `coins/bitcoin/market_chart` | Bitcoin daily price and cap | global |
| `global` | How big is the crypto market? | global |
| `coins/markets` | A table of coins by market cap | global |

## Code

### Bitcoin, daily, last 365 days

File: [`recipes/coingecko_bitcoin_daily_last_365_days.py`](../recipes/coingecko_bitcoin_daily_last_365_days.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import requests, pandas as pd
u = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=365&interval=daily"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["prices"], columns=["ts", "price"])
df["date"] = pd.to_datetime(df.ts, unit="ms")
print(df.set_index("date")["price"].tail())
```

**Google Sheets:** No native JSON import — use the Python recipe.

**How to read it:** Aggregated across exchanges; the last point is 'now', not a close — drop it for a daily series.

### The whole market: cap and dominance

File: [`recipes/coingecko_the_whole_market_cap_and_dominance.py`](../recipes/coingecko_the_whole_market_cap_and_dominance.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests
j = requests.get("https://api.coingecko.com/api/v3/global", timeout=30).json()["data"]
print("total cap USD (bn):", round(j["total_market_cap"]["usd"] / 1e9))
print("BTC dominance %:", round(j["market_cap_percentage"]["btc"], 1))
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Rising bitcoin dominance in a falling market is risk-off inside crypto; falling dominance in a rising market is the 'alt season' pattern.

### Several coins in one call

File: [`recipes/coingecko_several_coins_in_one_call.py`](../recipes/coingecko_several_coins_in_one_call.py). Not part of our weekly check. Try it before you rely on it.

```python
import requests, pandas as pd
u = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin,ethereum,solana&order=market_cap_desc"
df = pd.DataFrame(requests.get(u, timeout=30).json())
print(df[["id", "current_price", "market_cap", "price_change_percentage_24h"]])
```

**Google Sheets:** Use the Python recipe.

**How to read it:** Percentage changes are 24-hour rolling, not calendar-day.

## Licence of the data

CoinGecko terms: no copying, storing or redistributing of its data on any plan; 'Powered by CoinGecko' must be shown.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/coingecko/)
