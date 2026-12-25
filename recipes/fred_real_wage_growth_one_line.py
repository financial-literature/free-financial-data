# Real wage growth, one line
# Source: FRED, https://fred.stlouisfed.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/fred.md

# average hourly earnings minus CPI, both as 12-month changes
import pandas as pd
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=AHETPI,CPIAUCSL"
df = pd.read_csv(url, index_col="observation_date", parse_dates=True, na_values=".")
yoy = df.pct_change(12) * 100
real = (yoy["AHETPI"] - yoy["CPIAUCSL"]).dropna()
print(real.tail(12).round(2))
