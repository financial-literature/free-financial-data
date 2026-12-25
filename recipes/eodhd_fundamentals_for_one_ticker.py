# Fundamentals for one ticker
# Source: EODHD, https://eodhd.com/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eodhd.md

import requests
TOKEN = "YOUR_EODHD_TOKEN"
j = requests.get(f"https://eodhd.com/api/fundamentals/AAPL.US?api_token={TOKEN}", timeout=60).json()
print(j["General"]["Name"], j["Highlights"]["MarketCapitalization"], j["Highlights"]["PERatio"])
