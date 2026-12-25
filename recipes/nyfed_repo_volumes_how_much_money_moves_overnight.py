# Repo volumes: how much money moves overnight
# Source: NY Fed Markets Data, https://markets.newyorkfed.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nyfed.md

import requests, pandas as pd
u = "https://markets.newyorkfed.org/api/rates/secured/sofr/last/250.json"
df = pd.DataFrame(requests.get(u, timeout=30).json()["refRates"])
df["date"] = pd.to_datetime(df.effectiveDate)
print(df.set_index("date")[["percentRate", "volumeInBillions"]].resample("ME").mean().tail(6).round(2))
