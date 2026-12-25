# AUD/USD and the TWI
# Source: RBA statistical tables, https://www.rba.gov.au/statistics/tables/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/rba.md

# table F11.1: exchange rates, monthly (dates are DD/MM/YYYY)
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
r = requests.get("https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv", headers=H, timeout=30)
df = pd.read_csv(io.StringIO(r.text), skiprows=10)
df = df.rename(columns={df.columns[0]: "date"})
df["date"] = pd.to_datetime(df.date, dayfirst=True)
print(df.set_index("date")[["FXRUSD", "FXRTWI"]].tail())
