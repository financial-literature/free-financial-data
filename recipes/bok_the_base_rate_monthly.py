# The base rate, monthly
# Source: BOK ECOS, https://ecos.bok.or.kr/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/bok.md

# statistic 722Y001 (Bank of Korea base rate), item 0101000, monthly — last ten months
import requests, pandas as pd
KEY = "sample"   # the sample key answers at most 10 rows; use your own free key for history
u = f"https://ecos.bok.or.kr/api/StatisticSearch/{KEY}/json/kr/1/10/722Y001/M/202601/202612/0101000"
rows = requests.get(u, timeout=30).json()["StatisticSearch"]["row"]
df = pd.DataFrame(rows)
s = df.set_index(pd.to_datetime(df.TIME, format="%Y%m"))["DATA_VALUE"].astype(float)
print(s.tail())
