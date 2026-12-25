# Real total return, a century
# Source: Shiller long-run data, http://www.econ.yale.edu/~shiller/data.htm
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/shiller.md

import pandas as pd
df = pd.read_excel("http://www.econ.yale.edu/~shiller/data/ie_data.xls", sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[1]: "P", df.columns[2]: "D", df.columns[4]: "CPI"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()].astype({"P": float, "D": float, "CPI": float})
real_p = df.P / df.CPI * df.CPI.iloc[-1]
print(real_p.iloc[[0, -1]])
