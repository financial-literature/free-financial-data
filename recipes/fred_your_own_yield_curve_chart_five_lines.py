# Your own yield-curve chart, five lines
# Source: FRED, https://fred.stlouisfed.org/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/fred.md

# 10-year minus 2-year Treasury spread, monthly, since 1980
import pandas as pd
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y2Y"
df = pd.read_csv(url, index_col="observation_date", parse_dates=True, na_values=".")
spread = df["T10Y2Y"].resample("ME").last()["1980":]
print(spread.tail())      # spread.plot(title="10y − 2y spread, pp")
