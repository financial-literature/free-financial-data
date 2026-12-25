# The cash rate target, daily
# Source: RBA statistical tables, https://www.rba.gov.au/statistics/tables/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/rba.md

# table F1: money market rates, daily. Declare who you are; a generic scripted UA is refused.
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
r = requests.get("https://www.rba.gov.au/statistics/tables/csv/f1-data.csv", headers=H, timeout=30)
df = pd.read_csv(io.StringIO(r.text), skiprows=10)
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, format="%d-%b-%Y")
print(df.set_index("date")["FIRMMCRTD"].dropna().drop_duplicates().tail(8))   # cash rate target, only the changes
