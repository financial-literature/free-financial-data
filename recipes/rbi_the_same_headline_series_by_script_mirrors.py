# The same headline series by script (mirrors)
# Source: RBI DBIE, https://data.rbi.org.in/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/rbi.md

# FRED mirrors the Indian policy rate (INTDSRINM193N, discount rate) and USD/INR (DEXINUS)
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXINUS"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print(df.dropna().tail())
