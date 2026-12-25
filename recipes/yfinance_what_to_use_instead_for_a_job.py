# What to use instead for a job
# Source: yfinance, https://github.com/ranaroussi/yfinance
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/yfinance.md

# the same daily bars from a source with terms: Twelve Data (free tier) — see its card
import requests, pandas as pd
u = "https://api.twelvedata.com/time_series?symbol=AAPL&interval=1day&outputsize=30&apikey=demo"
df = pd.DataFrame(requests.get(u, timeout=30).json()["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
