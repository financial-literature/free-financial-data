# Nikkei 225 daily closes
# Source: Nikkei Indexes, https://indexes.nikkei.co.jp/en/nkave/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/nikkei.md

# the publisher's daily CSV; identify yourself — generic script user-agents are refused (Cloudflare 1010)
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, errors="coerce")
s = df.dropna(subset=["date"]).set_index("date")["Close"].astype(float)
print(s.tail())
