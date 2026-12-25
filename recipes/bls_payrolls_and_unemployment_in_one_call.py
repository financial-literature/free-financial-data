# Payrolls and unemployment in one call
# Source: BLS API, https://www.bls.gov/developers/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bls.md

# two series in one POST (no key: up to 25 series per request, 10 years)
import requests, pandas as pd
body = {"seriesid": ["CES0000000001", "LNS14000000"], "startyear": "2022", "endyear": "2026"}
r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", json=body, timeout=30).json()
out = {}
for s in r["Results"]["series"]:
    d = pd.DataFrame(s["data"]); d = d[d.period.str.startswith("M")]
    d["date"] = pd.to_datetime(d.year + "-" + d.period.str[1:] + "-01")
    out[s["seriesID"]] = d.set_index("date")["value"].astype(float).sort_index()
df = pd.DataFrame(out); df["payroll_change_k"] = df["CES0000000001"].diff()
print(df.tail(6))
