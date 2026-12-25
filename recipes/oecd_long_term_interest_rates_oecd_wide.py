# Long-term interest rates, OECD-wide
# Source: OECD Data Explorer, https://data-explorer.oecd.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/oecd.md

import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,4.0/USA+JPN+DEU+KOR.M.IRLT.PA.....?format=csvfilewithlabels&startPeriod=2023-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df.pivot_table(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
