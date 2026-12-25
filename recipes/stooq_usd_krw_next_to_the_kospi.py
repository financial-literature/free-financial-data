# USD/KRW next to the KOSPI
# Source: Stooq, https://stooq.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/stooq.md

# Stooq no longer hands this file to a plain script request (since about March 2026).
# For a script, use a source with published terms (Twelve Data, EODHD, Tiingo).
# Here: download the CSV by hand on Stooq's Historical data page, then read the file.
import pandas as pd
def stooq_file(path):
    d = pd.read_csv(path)
    assert "Date" in d.columns, "web page, not data"
    return d.set_index(pd.to_datetime(d.Date))["Close"]
df = pd.DataFrame({"kospi": stooq_file("kospi_d.csv"), "usdkrw": stooq_file("usdkrw_d.csv")}).dropna()
print(df.tail())
