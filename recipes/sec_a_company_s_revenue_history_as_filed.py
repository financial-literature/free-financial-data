# A company's revenue history, as filed
# Source: SEC EDGAR APIs, https://www.sec.gov/search-filings/edgar-application-programming-interfaces
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/sec.md

# Apple: annual revenue from the XBRL facts (CIK 320193). Declare who you are or EDGAR refuses.
import requests, pandas as pd
H = {"User-Agent": "Your Name your@email.com"}
j = requests.get("https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json", headers=H, timeout=60).json()
facts = j["facts"]["us-gaap"]["RevenueFromContractWithCustomerExcludingAssessedTax"]["units"]["USD"]
df = pd.DataFrame(facts)
fy = df[(df.form == "10-K") & (df.fp == "FY") & df.frame.notna() & ~df.frame.str.contains("Q", na=False)]
print(fy[["fy", "end", "val", "frame"]].drop_duplicates("frame").tail(6))
