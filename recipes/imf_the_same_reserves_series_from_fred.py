# The same reserves series from FRED
# Source: IMF Data, https://data.imf.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/imf.md

# for scripted pulls of an IMF series FRED mirrors, use the FRED id (total reserves ex gold, Korea)
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=TRESEGKRM052N"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print(df.dropna().tail())
