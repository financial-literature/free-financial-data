# One metric across every filer (frames)
# Source: SEC EDGAR APIs, https://www.sec.gov/search-filings/edgar-application-programming-interfaces
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/sec.md

# every company that reported Revenues for calendar 2024
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2024.json", headers=H, timeout=60).json()
df = pd.DataFrame(j["data"]).sort_values("val", ascending=False)
print(df[["entityName", "val", "end"]].head(10))
