# Won per dollar, daily
# Source: BOK ECOS, https://ecos.bok.or.kr/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bok.md

# statistic 731Y001 (exchange rates), item 0000001 (USD), daily
import requests, pandas as pd
KEY = "YOUR_ECOS_KEY"   # the sample key answers at most 10 rows
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/100/731Y001/D/20260101/20261231/0000001"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m%d"))["DATA_VALUE"].astype(float)
print(s.tail())
