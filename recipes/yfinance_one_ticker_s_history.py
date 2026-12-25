# One ticker's history
# Source: yfinance, https://github.com/ranaroussi/yfinance
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/yfinance.md

# pip install yfinance requests_cache
import yfinance as yf
import requests_cache
session = requests_cache.CachedSession("yf.cache", expire_after=3600)
df = yf.download("AAPL", period="1y", auto_adjust=True, session=session, progress=False)
print(df.tail())
