# Inflation for a set of countries
# Source: World Bank Indicators API, https://data.worldbank.org/
# Part of our weekly check; it had a problem on 2026-12-19.
# Licence of the data: see ../sources/worldbank.md

# one call per country (the multi-country form KR;JP and some larger requests answered 502 when we checked)
import requests, pandas as pd
out = {}
for c in ["KR", "JP", "SG", "US", "DE"]:
    u = f"https://api.worldbank.org/v2/country/{c}/indicator/FP.CPI.TOTL.ZG?format=json&mrv=5"
    rows = requests.get(u, timeout=30).json()[1]
    out[rows[0]["country"]["value"]] = {r["date"]: r["value"] for r in rows}
print(pd.DataFrame(out).sort_index().round(1))
