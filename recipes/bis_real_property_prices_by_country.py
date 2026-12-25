# Real property prices by country
# Source: BIS Data Portal, https://data.bis.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bis.md

import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q.US+KR+DE+AU.R.628?format=csv&startPeriod=2015-01-01"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=120).text))
print(df.pivot(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
