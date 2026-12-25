# USD/CAD, daily
# Source: Bank of Canada Valet API, https://www.bankofcanada.ca/valet/docs
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/boc.md

import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=60"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame([(o["d"], float(o["FXUSDCAD"]["v"])) for o in j["observations"]], columns=["date", "cad_per_usd"])
print(df.set_index(pd.to_datetime(df.date))["cad_per_usd"].tail())
