# Insider trades: the Form 4 list
# Source: SEC EDGAR APIs, https://www.sec.gov/search-filings/edgar-application-programming-interfaces
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/sec.md

# every Form 4 a company filed, newest first, from the submissions index
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/submissions/CIK0000320193.json", headers=H, timeout=60).json()
f = pd.DataFrame(j["filings"]["recent"])
form4 = f[f.form == "4"][["filingDate", "accessionNumber", "primaryDocument"]]
print(form4.head(10))
# open one: https://www.sec.gov/Archives/edgar/data/320193/<accessionNumber without dashes>/<primaryDocument>
