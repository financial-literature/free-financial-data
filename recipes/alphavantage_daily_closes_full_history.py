# Daily closes, full history
# Source: Alpha Vantage, https://www.alphavantage.co/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/alphavantage.md

import requests, pandas as pd
KEY = "demo"   # the demo key answers this IBM example; use your own key for anything else
u = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&outputsize=full&apikey={KEY}"
j = requests.get(u, timeout=30).json()
assert "Time Series (Daily)" in j, j
df = pd.DataFrame(j["Time Series (Daily)"]).T.astype(float).sort_index()
df.index = pd.to_datetime(df.index)
print(df["4. close"].tail())
