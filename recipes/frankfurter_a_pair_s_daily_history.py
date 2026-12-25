# A pair's daily history
# Source: Frankfurter, https://frankfurter.dev/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/frankfurter.md

import requests, pandas as pd
u = "https://api.frankfurter.dev/v1/2024-01-01..?base=USD&symbols=KRW,JPY"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame(j["rates"]).T
df.index = pd.to_datetime(df.index)
print(df.sort_index().tail())
