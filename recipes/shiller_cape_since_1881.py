# CAPE since 1881
# Source: Shiller long-run data, http://www.econ.yale.edu/~shiller/data.htm
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/shiller.md

# pip install xlrd  (needed for .xls)
import pandas as pd
u = "http://www.econ.yale.edu/~shiller/data/ie_data.xls"
df = pd.read_excel(u, sheet_name="Data", skiprows=7)
df = df.rename(columns={df.columns[0]: "date", df.columns[12]: "CAPE"})
df = df[pd.to_numeric(df.date, errors="coerce").notna()]
df["year"] = df.date.astype(float)
print(df[["year", "CAPE"]].dropna().tail())
