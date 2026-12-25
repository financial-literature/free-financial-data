# One-minute candles for the last day
# Source: Binance public API, https://www.binance.com/en/binance-api
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/binance.md

import requests, pandas as pd
u = "https://api.binance.com/api/v3/klines?symbol=ETHUSDT&interval=1m&limit=1000"
df = pd.DataFrame(requests.get(u, timeout=30).json()).iloc[:, :6]
df.columns = ["open_time", "open", "high", "low", "close", "volume"]
df["time"] = pd.to_datetime(df.open_time, unit="ms")
print(df.set_index("time")[["close", "volume"]].astype(float).tail())
