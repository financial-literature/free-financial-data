# The long rate since 1871
# Source: Shiller long-run data, http://www.econ.yale.edu/~shiller/data.htm
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/shiller.md

import pandas as pd
df = pd.read_excel("http://www.econ.yale.edu/~shiller/data/ie_data.xls", sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[5]: "GS10"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()]
print(df[["date", "GS10"]].tail())
