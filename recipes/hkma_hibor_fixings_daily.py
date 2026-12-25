# HIBOR fixings, daily
# Source: HKMA API, https://apidocs.hkma.gov.hk/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/hkma.md

import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/monthly-statistical-bulletin/er-ir/hk-interbank-ir-daily?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_day)
print(df.set_index("date")[["ir_overnight", "ir_1m", "ir_3m"]].sort_index().tail())
