# EFFR against the target range
# Source: NY Fed Markets Data, https://markets.newyorkfed.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nyfed.md

# effective fed funds (NY Fed) next to the target ceiling (FRED)
import requests, pandas as pd
e = pd.DataFrame(requests.get("https://markets.newyorkfed.org/api/rates/unsecured/effr/last/60.json", timeout=30).json()["refRates"])
effr = e.set_index(pd.to_datetime(e.effectiveDate))["percentRate"].sort_index()
top = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU", index_col="observation_date", parse_dates=True, na_values=".")["DFEDTARU"]
print(pd.concat([effr, top], axis=1).dropna().tail())
