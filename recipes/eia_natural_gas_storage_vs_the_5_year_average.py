# Natural gas storage vs the 5-year average
# Source: EIA API, https://www.eia.gov/opendata/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eia.md

# working gas in underground storage, weekly, lower 48
import requests, pandas as pd
KEY = "YOUR_EIA_KEY"
u = ("https://api.eia.gov/v2/natural-gas/stor/wkly/data/?api_key=" + KEY + "&frequency=weekly&data[0]=value"
     "&facets[series][]=NW2_EPG0_SWO_R48_BCF&sort[0][column]=period&sort[0][direction]=desc&length=300")
df = pd.DataFrame(requests.get(u, timeout=60).json()["response"]["data"])
s = df.set_index(pd.to_datetime(df.period))["value"].astype(float).sort_index()
wk = s.groupby(s.index.isocalendar().week)
print(pd.DataFrame({"latest": s.tail(1), "5y_avg_same_week": wk.mean().loc[s.index[-1].isocalendar().week]}))
