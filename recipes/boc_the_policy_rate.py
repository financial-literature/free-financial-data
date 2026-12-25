# The policy rate
# Source: Bank of Canada Valet API, https://www.bankofcanada.ca/valet/docs
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/boc.md

import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/V39079/json?start_date=2020-01-01"
j = requests.get(u, timeout=30).json()
df = pd.DataFrame([(o["d"], float(o["V39079"]["v"])) for o in j["observations"]], columns=["date", "target"])
print(df.drop_duplicates("target").tail(8))
