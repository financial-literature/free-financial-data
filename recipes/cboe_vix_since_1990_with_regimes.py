# VIX since 1990, with regimes
# Source: Cboe index data, https://www.cboe.com/tradable_products/vix/vix_historical_data/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/cboe.md

import pandas as pd
u = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
df = pd.read_csv(u, parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")
vix = df["CLOSE"]
print(vix.tail(), "\nabove 30 on", (vix > 30).sum(), "days of", len(vix))
