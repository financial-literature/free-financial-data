# Excel: the Data Finder without code
# Source: BLS API, https://www.bls.gov/developers/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bls.md

# the same numbers from the CSV the Data Finder exports (download first)
import pandas as pd
df = pd.read_csv("SeriesReport.csv", skiprows=11)   # header rows vary by export
print(df.head())
