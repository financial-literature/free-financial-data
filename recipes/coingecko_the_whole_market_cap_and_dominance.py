# The whole market: cap and dominance
# Source: CoinGecko API, https://www.coingecko.com/en/api
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/coingecko.md

import requests
j = requests.get("https://api.coingecko.com/api/v3/global", timeout=30).json()["data"]
print("total cap USD (bn):", round(j["total_market_cap"]["usd"] / 1e9))
print("BTC dominance %:", round(j["market_cap_percentage"]["btc"], 1))
