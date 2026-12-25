# The same headline series without the portal
# Source: China NBS data portal, https://data.stats.gov.cn/english/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nbs.md

# FRED mirrors the headline Chinese series (OECD-sourced), pullable by script
import pandas as pd
u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CHNCPIALLMINMEI"
df = pd.read_csv(u, index_col="observation_date", parse_dates=True, na_values=".")
print((df.iloc[:, 0].pct_change(12) * 100).dropna().tail(6).round(1))
