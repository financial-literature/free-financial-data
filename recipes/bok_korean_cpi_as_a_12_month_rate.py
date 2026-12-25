# Korean CPI as a 12-month rate
# Source: BOK ECOS, https://ecos.bok.or.kr/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bok.md

# statistic 901Y009 (consumer price index), item 0 (all items), monthly
import requests, pandas as pd
KEY = "YOUR_ECOS_KEY"   # the sample key answers at most 10 rows
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/200/901Y009/M/201001/202612/0"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m"))["DATA_VALUE"].astype(float)
print((s.pct_change(12) * 100).dropna().tail(6).round(1))
