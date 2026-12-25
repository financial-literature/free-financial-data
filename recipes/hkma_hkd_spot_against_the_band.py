# HKD spot against the band
# Source: HKMA API, https://apidocs.hkma.gov.hk/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/hkma.md

import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/monthly-statistical-bulletin/er-ir/er-eeri-daily?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_day)
print(df.set_index("date")[["usd"]].sort_index().tail())     # HKD per USD; the band is 7.75–7.85
