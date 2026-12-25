# An option contract's daily bars
# Source: Polygon.io, https://massive.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/polygon.md

import requests, pandas as pd
KEY = "YOUR_POLYGON_KEY"
u = f"https://api.massive.com/v2/aggs/ticker/O:AAPL260117C00200000/range/1/day/2026-01-01/2026-09-08?apiKey={KEY}"
print(requests.get(u, timeout=30).json().get("resultsCount"))
