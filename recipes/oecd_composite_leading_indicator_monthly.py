# Composite leading indicator, monthly
# Source: OECD Data Explorer, https://data-explorer.oecd.org/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/oecd.md

# CLI, amplitude adjusted, United States
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,4.1/USA.M.LI...AA...H"
     "?format=csvfilewithlabels&startPeriod=2022-01")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=60).text))
print(df[["TIME_PERIOD", "OBS_VALUE"]].tail())
