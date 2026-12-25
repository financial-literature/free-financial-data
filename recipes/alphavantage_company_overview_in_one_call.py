# Company overview in one call
# Source: Alpha Vantage, https://www.alphavantage.co/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/alphavantage.md

import requests, pandas as pd
KEY = "YOUR_ALPHAVANTAGE_KEY"
j = requests.get(f"https://www.alphavantage.co/query?function=OVERVIEW&symbol=IBM&apikey={KEY}", timeout=30).json()
print({k: j.get(k) for k in ["Name", "Sector", "MarketCapitalization", "PERatio", "DividendYield", "52WeekHigh", "52WeekLow"]})
