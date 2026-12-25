# Several symbols in one call
# Source: Twelve Data, https://twelvedata.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/twelvedata.md

import requests, pandas as pd
KEY = "YOUR_TWELVEDATA_KEY"
u = f"https://api.twelvedata.com/time_series?symbol=AAPL,MSFT,BTC/USD&interval=1day&outputsize=30&apikey={KEY}"
j = requests.get(u, timeout=30).json()
closes = {s: pd.Series({v["datetime"]: float(v["close"]) for v in j[s]["values"]}) for s in j}
print(pd.DataFrame(closes).sort_index().tail())
