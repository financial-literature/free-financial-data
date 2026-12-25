# Archive years
# Source: Nikkei Indexes, https://indexes.nikkei.co.jp/en/nkave/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nikkei.md

# the archive page lists yearly files; read one year
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv"   # recent; older years from the archive page
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
print(len(df), "rows")
