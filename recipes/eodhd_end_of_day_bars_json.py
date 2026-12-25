# End-of-day bars, JSON
# Source: EODHD, https://eodhd.com/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/eodhd.md

import requests, pandas as pd
TOKEN = "demo"   # MCD.US works with demo; use your token for anything else
u = f"https://eodhd.com/api/eod/MCD.US?api_token={TOKEN}&fmt=json&from=2026-01-01"
df = pd.DataFrame(requests.get(u, timeout=30).json()).set_index("date")
print(df[["close", "adjusted_close", "volume"]].tail())
