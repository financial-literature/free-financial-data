# Ringgit per dollar, closing session
# Source: BNM OpenAPI, https://apikijangportal.bnm.gov.my/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bnm.md

import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
u = "https://api.bnm.gov.my/public/exchange-rate/USD/year/2026?session=1700&quote=rm"
df = pd.DataFrame(requests.get(u, headers=H, timeout=30).json()["data"])
df = pd.json_normalize(df.to_dict("records"))
print(df[["date", "rate.buying_rate", "rate.selling_rate"]].tail())
