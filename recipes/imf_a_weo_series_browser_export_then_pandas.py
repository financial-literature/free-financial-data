# A WEO series (browser export, then pandas)
# Source: IMF Data, https://data.imf.org/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/imf.md

# data.imf.org → World Economic Outlook → pick countries and indicators → Export CSV, then
import pandas as pd
df = pd.read_csv("WEO_export.csv")
print(df.head())
