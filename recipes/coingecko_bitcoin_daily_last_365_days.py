# Bitcoin, daily, last 365 days
# Source: CoinGecko API, https://www.coingecko.com/en/api
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/coingecko.md

import requests, pandas as pd
u = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=365&interval=daily"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["prices"], columns=["ts", "price"])
df["date"] = pd.to_datetime(df.ts, unit="ms")
print(df.set_index("date")["price"].tail())
