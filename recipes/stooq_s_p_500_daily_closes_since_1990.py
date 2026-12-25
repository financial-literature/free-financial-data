# S&P 500 daily closes since 1990
# Source: Stooq, https://stooq.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/stooq.md

# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
df = pd.read_csv("spx_d.csv")                # the file you downloaded for ^spx
assert "Date" in df.columns, "this is a web page, not data: download it again by hand"
s = df.set_index(pd.to_datetime(df.Date))["Close"]
print(s["1990":].tail())
