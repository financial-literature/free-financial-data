# Latest rates for one base
# Source: Frankfurter, https://frankfurter.dev/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/frankfurter.md

import requests, pandas as pd
j = requests.get("https://api.frankfurter.dev/v1/latest?base=SGD", timeout=30).json()
print(j["date"]); print(pd.Series(j["rates"]).sort_values().head())
