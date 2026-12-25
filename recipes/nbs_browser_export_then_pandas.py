# Browser export, then pandas
# Source: China NBS data portal, https://data.stats.gov.cn/english/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/nbs.md

# 1. data.stats.gov.cn/english → Monthly Data → pick indicators → Download (xlsx)
# 2. read the file
import pandas as pd
df = pd.read_excel("Monthly_Data.xlsx", skiprows=2)
print(df.head())
