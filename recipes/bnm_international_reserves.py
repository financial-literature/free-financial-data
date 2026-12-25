# International reserves
# Source: BNM OpenAPI, https://apikijangportal.bnm.gov.my/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bnm.md

import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
u = "https://api.bnm.gov.my/public/msb/1.3?year=2026"   # Monthly Statistical Bulletin table 1.3
j = requests.get(u, headers=H, timeout=30).json()
print(pd.DataFrame(j["data"]).tail())
