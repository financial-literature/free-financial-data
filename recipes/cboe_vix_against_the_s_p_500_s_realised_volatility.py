# VIX against the S&P 500's realised volatility
# Source: Cboe index data, https://www.cboe.com/tradable_products/vix/vix_historical_data/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/cboe.md

# implied (VIX) vs realised (21-day, annualised) using FRED for the index (SP500, last ten years)
import pandas as pd, numpy as np
vix = pd.read_csv("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv", parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")["CLOSE"]
spx = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500", parse_dates=[0], index_col=0, na_values=".").iloc[:, 0].dropna()
rv = np.log(spx).diff().rolling(21).std() * np.sqrt(252) * 100
print(pd.DataFrame({"VIX": vix, "realised": rv}).dropna().tail())
