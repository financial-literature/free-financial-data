# Convert a series into another currency
# Source: Frankfurter, https://frankfurter.dev/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/frankfurter.md

# a monthly series in USD (say, an index) into EUR at month-end fixes
import requests, pandas as pd
fx = pd.DataFrame(requests.get("https://api.frankfurter.dev/v1/2023-01-01..?base=USD&symbols=EUR", timeout=30).json()["rates"]).T
fx.index = pd.to_datetime(fx.index)
monthly = fx["EUR"].resample("ME").last()
print(monthly.tail())
