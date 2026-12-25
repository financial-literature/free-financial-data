# Year-on-year return in yen and in dollars
# Source: Nikkei Indexes, https://indexes.nikkei.co.jp/en/nkave/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nikkei.md

import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
nk = pd.read_csv(io.StringIO(requests.get("https://indexes.nikkei.co.jp/nkave/historical/nikkei_stock_average_daily_en.csv", headers=H, timeout=30).text))
nk = nk.rename(columns={nk.columns[0]: "date"}); nk["date"] = pd.to_datetime(nk.date, errors="coerce")
nk = nk.dropna(subset=["date"]).set_index("date")["Close"].astype(float)
jpy = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS", index_col="observation_date", parse_dates=True, na_values=".")["DEXJPUS"]
usd = (nk / jpy).dropna()
print(pd.DataFrame({"yen": nk.pct_change(250), "usd": usd.pct_change(250)}).dropna().tail(3).round(3))
