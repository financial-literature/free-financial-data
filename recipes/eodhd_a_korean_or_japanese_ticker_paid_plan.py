# A Korean or Japanese ticker (paid plan)
# Source: EODHD, https://eodhd.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eodhd.md

import requests, pandas as pd
TOKEN = "YOUR_EODHD_TOKEN"
u = f"https://eodhd.com/api/eod/005930.KO?api_token={TOKEN}&fmt=json&from=2025-01-01"   # Samsung Electronics
df = pd.DataFrame(requests.get(u, timeout=30).json()).set_index("date")
print(df[["close", "adjusted_close"]].tail())
