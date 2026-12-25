# The number they saw at the time (ALFRED vintages)
# Source: FRED, https://fred.stlouisfed.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/fred.md

# real GDP as it was published on a given day — needs a free API key
import requests, pandas as pd
KEY = "YOUR_FRED_KEY"
u = ("https://api.stlouisfed.org/fred/series/observations?series_id=GDPC1"
     f"&realtime_start=2020-07-30&realtime_end=2020-07-30&api_key={KEY}&file_type=json")
obs = requests.get(u, timeout=30).json()["observations"]
df = pd.DataFrame(obs)[["date", "value"]].set_index("date").astype(float)
print(df.tail(4))     # Q2 2020 as first reported, before revisions
