# SOFR, last 30 business days
# Source: NY Fed Markets Data, https://markets.newyorkfed.org/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/nyfed.md

import requests, pandas as pd
u = "https://markets.newyorkfed.org/api/rates/secured/sofr/last/30.json"
df = pd.DataFrame(requests.get(u, timeout=30).json()["refRates"])
s = df.set_index(pd.to_datetime(df.effectiveDate))["percentRate"].sort_index()
print(s.tail(10))
