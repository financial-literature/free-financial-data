# Harmonised unemployment, several countries
# Source: OECD Data Explorer, https://data-explorer.oecd.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/oecd.md

import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/USA+JPN+KOR+DEU..._Z.Y._T.Y_GE15..M"
     "?format=csvfilewithlabels&startPeriod=2024-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df.pivot_table(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE").tail())
