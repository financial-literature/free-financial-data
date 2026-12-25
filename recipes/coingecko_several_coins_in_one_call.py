# Several coins in one call
# Source: CoinGecko API, https://www.coingecko.com/en/api
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/coingecko.md

import requests, pandas as pd
u = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin,ethereum,solana&order=market_cap_desc"
df = pd.DataFrame(requests.get(u, timeout=30).json())
print(df[["id", "current_price", "market_cap", "price_change_percentage_24h"]])
