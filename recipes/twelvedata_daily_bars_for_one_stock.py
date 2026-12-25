# Daily bars for one stock
# Source: Twelve Data, https://twelvedata.com/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/twelvedata.md

import requests, pandas as pd
KEY = "demo"   # works for AAPL; use your own key for anything else
u = f"https://api.twelvedata.com/time_series?symbol=AAPL&interval=1day&outputsize=100&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
