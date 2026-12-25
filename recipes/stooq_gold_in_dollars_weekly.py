# Gold in dollars, weekly
# Source: Stooq, https://stooq.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/stooq.md

# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
d = pd.read_csv("xauusd_w.csv")               # downloaded with Interval: Weekly
assert "Date" in d.columns
print(d.set_index(pd.to_datetime(d.Date))["Close"].tail())
