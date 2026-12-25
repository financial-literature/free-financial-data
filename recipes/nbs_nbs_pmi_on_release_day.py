# NBS PMI on release day
# Source: China NBS data portal, https://data.stats.gov.cn/english/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nbs.md

# the manufacturing PMI is published on the last day of the month in the NBS press release;
# the portal table is Monthly Data → Purchasing Managers' Index → Manufacturing PMI (browser export)
import pandas as pd
df = pd.read_excel("PMI.xlsx", skiprows=2)
print(df.head())
