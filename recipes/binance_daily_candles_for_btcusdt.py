# Daily candles for BTCUSDT
# Source: Binance public API, https://www.binance.com/en/binance-api
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/binance.md

import requests, pandas as pd
u = "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=365"
cols = ["open_time", "open", "high", "low", "close", "volume", "close_time", "quote_vol", "trades", "tb_base", "tb_quote", "ignore"]
df = pd.DataFrame(requests.get(u, timeout=30).json(), columns=cols)
df["date"] = pd.to_datetime(df.open_time, unit="ms")
print(df.set_index("date")[["open", "high", "low", "close", "volume"]].astype(float).tail())
