# Singapore CPI, all items
# Source: SingStat Table Builder API, https://tablebuilder.singstat.gov.sg/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/singstat.md

# table M213751: CPI by division, monthly (2024 = 100)
import requests, pandas as pd
u = "https://tablebuilder.singstat.gov.sg/api/table/tabledata/M213751?seriesNoORrowNo=1&limit=120"
j = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
row = j["Data"]["row"][0]
df = pd.DataFrame(row["columns"])
s = df.set_index(pd.to_datetime(df.key, format="%Y %b"))["value"].astype(float).sort_index()
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
