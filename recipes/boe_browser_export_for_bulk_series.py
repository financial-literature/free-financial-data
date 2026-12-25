# Browser export for bulk series
# Source: Bank of England Database, https://www.bankofengland.co.uk/boeapps/database/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/boe.md

# after exporting from the Interactive Database (Excel/CSV), read the file
import pandas as pd
df = pd.read_csv("BoE-Database_export.csv", skiprows=0)
print(df.head())
