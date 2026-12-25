# The Pink Sheet: monthly commodity prices since 1960
# Source: World Bank Indicators API, https://data.worldbank.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/worldbank.md

import pandas as pd
u = "https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Historical-Data-Monthly.xlsx"
df = pd.read_excel(u, sheet_name="Monthly Prices", skiprows=4)
df = df.rename(columns={df.columns[0]: "month"}).dropna(subset=["month"])
print(df[["month", "CRUDE_BRENT", "GOLD", "WHEAT_US_HRW"]].tail())
