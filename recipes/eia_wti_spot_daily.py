# WTI spot, daily
# Source: EIA API, https://www.eia.gov/opendata/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/eia.md

# Cushing WTI spot price, most recent 60 days
import requests, pandas as pd
KEY = "DEMO_KEY"   # replace with your free key; DEMO_KEY is rate-limited
u = ("https://api.eia.gov/v2/petroleum/pri/spt/data/?api_key=" + KEY + "&frequency=daily&data[0]=value"
     "&facets[series][]=RWTC&sort[0][column]=period&sort[0][direction]=desc&length=60")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
print(s.tail())
