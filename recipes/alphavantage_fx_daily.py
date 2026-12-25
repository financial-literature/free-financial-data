# FX daily
# Source: Alpha Vantage, https://www.alphavantage.co/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/alphavantage.md

import requests, pandas as pd
KEY = "YOUR_ALPHAVANTAGE_KEY"
u = f"https://www.alphavantage.co/query?function=FX_DAILY&from_symbol=USD&to_symbol=KRW&outputsize=compact&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["Time Series FX (Daily)"]).T.astype(float).sort_index()
print(df.tail())
