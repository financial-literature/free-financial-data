# Daily aggregates for a stock
# Source: Polygon.io, https://massive.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/polygon.md

import requests, pandas as pd
KEY = "YOUR_POLYGON_KEY"
u = f"https://api.massive.com/v2/aggs/ticker/AAPL/range/1/day/2026-01-01/2026-09-08?adjusted=true&sort=asc&limit=500&apiKey={KEY}"
df = pd.DataFrame(requests.get(u, timeout=30).json()["results"])
df["date"] = pd.to_datetime(df.t, unit="ms")
print(df.set_index("date")[["o", "h", "l", "c", "v"]].tail())
