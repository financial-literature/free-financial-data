# Previous close for a list
# Source: Polygon.io, https://massive.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/polygon.md

import requests, time
KEY = "YOUR_POLYGON_KEY"
for t in ["AAPL", "MSFT", "NVDA"]:
    j = requests.get(f"https://api.massive.com/v2/aggs/ticker/{t}/prev?adjusted=true&apiKey={KEY}", timeout=30).json()
    print(t, j["results"][0]["c"])
    time.sleep(13)   # free tier: 5 calls a minute
