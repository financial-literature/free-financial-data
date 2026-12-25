# Benchmark bond yields
# Source: Bank of Canada Valet API, https://www.bankofcanada.ca/valet/docs
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/boc.md

import requests, pandas as pd
u = "https://www.bankofcanada.ca/valet/observations/group/bond_yields_benchmark/json?recent=10"
j = requests.get(u, timeout=30).json()
print(pd.DataFrame(j["observations"]).tail(3).T)
