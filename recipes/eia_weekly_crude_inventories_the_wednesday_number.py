# Weekly crude inventories (the Wednesday number)
# Source: EIA API, https://www.eia.gov/opendata/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eia.md

# US commercial crude stocks excluding SPR, weekly
import requests, pandas as pd
KEY = "YOUR_EIA_KEY"
u = ("https://api.eia.gov/v2/petroleum/stoc/wstk/data/?api_key=" + KEY + "&frequency=weekly&data[0]=value"
     "&facets[series][]=WCESTUS1&sort[0][column]=period&sort[0][direction]=desc&length=104")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
print(s.diff().tail(8))      # weekly build (+) or draw (−), thousand barrels
