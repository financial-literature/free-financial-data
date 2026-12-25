# World Bank for the annual picture
# Source: RBI DBIE, https://data.rbi.org.in/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/rbi.md

import requests, pandas as pd
u = "https://api.worldbank.org/v2/country/IN/indicator/FP.CPI.TOTL.ZG?format=json&mrv=10"
df = pd.DataFrame(requests.get(u, timeout=30).json()[1])
print(df[["date", "value"]])
