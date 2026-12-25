# The aggregate balance and base rate
# Source: HKMA API, https://apidocs.hkma.gov.hk/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/hkma.md

import requests, pandas as pd
u = "https://api.hkma.gov.hk/public/market-data-and-statistics/daily-monetary-statistics/daily-figures-interbank-liquidity?pagesize=60"
df = pd.DataFrame(requests.get(u, timeout=30).json()["result"]["records"])
df["date"] = pd.to_datetime(df.end_of_date)
print(df.set_index("date")[["disc_win_base_rate", "closing_balance"]].sort_index().tail())
