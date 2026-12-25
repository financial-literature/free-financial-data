# Unemployment across a region
# Source: World Bank Indicators API, https://data.worldbank.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/worldbank.md

import requests, pandas as pd
u = "https://api.worldbank.org/v2/country/EAS/indicator/SL.UEM.TOTL.ZS?format=json&mrv=10"
rows = requests.get(u, timeout=30).json()[1]
print(pd.DataFrame([(r["date"], r["value"]) for r in rows], columns=["year", "East Asia & Pacific"]))
