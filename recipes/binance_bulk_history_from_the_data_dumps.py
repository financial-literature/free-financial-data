# Bulk history from the data dumps
# Source: Binance public API, https://www.binance.com/en/binance-api
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/binance.md

# monthly zipped CSVs: https://data.binance.vision/?prefix=data/spot/monthly/klines/BTCUSDT/1d/
import pandas as pd
u = "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/BTCUSDT-1d-2025-12.zip"
df = pd.read_csv(u, compression="zip", header=None).iloc[:, :6]
df.columns = ["open_time", "open", "high", "low", "close", "volume"]
print(df.head())
