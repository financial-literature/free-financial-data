# The term structure: 9-day, 30-day, 3-month
# Source: Cboe index data, https://www.cboe.com/tradable_products/vix/vix_historical_data/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/cboe.md

import pandas as pd
base = "https://cdn.cboe.com/api/global/us_indices/daily_prices/"
parts = {k: pd.read_csv(base + f + ".csv", parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")["CLOSE"] for k, f in
         {"9d": "VIX9D_History", "30d": "VIX_History", "3m": "VIX3M_History"}.items()}
ts = pd.DataFrame(parts).dropna()
ts["inverted"] = ts["9d"] > ts["3m"]
print(ts.tail())
