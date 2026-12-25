# CPI-U, 12-month change, no key
# Source: BLS API, https://www.bls.gov/developers/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/bls.md

# headline CPI-U (NSA index) → 12-month % change
import requests, pandas as pd
u = "https://api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0?startyear=2023&endyear=2026"
rows = requests.get(u, timeout=30).json()["Results"]["series"][0]["data"]
df = pd.DataFrame(rows)
df = df[df.period.str.startswith("M")]
df["date"] = pd.to_datetime(df.year + "-" + df.period.str[1:] + "-01")
s = pd.to_numeric(df.set_index("date")["value"], errors="coerce").sort_index()
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
