# An FX pair at 1-hour bars
# Source: Twelve Data, https://twelvedata.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/twelvedata.md

import requests, pandas as pd
KEY = "YOUR_TWELVEDATA_KEY"
u = f"https://api.twelvedata.com/time_series?symbol=USD/KRW&interval=1h&outputsize=200&timezone=UTC&apikey={KEY}"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["values"]).set_index("datetime").astype(float).sort_index()
print(df.tail())
