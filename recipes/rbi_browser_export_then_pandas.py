# Browser export, then pandas
# Source: RBI DBIE, https://data.rbi.org.in/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/rbi.md

# data.rbi.org.in → Statistics → select a table (e.g. Key Rates) → Export (xlsx/csv), then
import pandas as pd
df = pd.read_excel("RBI_export.xlsx", skiprows=3)
print(df.head())
