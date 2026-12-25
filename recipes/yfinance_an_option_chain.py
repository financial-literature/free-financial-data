# An option chain
# Source: yfinance, https://github.com/ranaroussi/yfinance
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/yfinance.md

import yfinance as yf
t = yf.Ticker("AAPL")
exp = t.options[0]
chain = t.option_chain(exp)
print(exp); print(chain.calls[["strike", "lastPrice", "impliedVolatility", "openInterest"]].head())
