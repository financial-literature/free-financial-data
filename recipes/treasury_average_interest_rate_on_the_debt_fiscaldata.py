# Average interest rate on the debt (FiscalData)
# Source: US Treasury data, https://home.treasury.gov/resource-center/data-chart-center/interest-rates/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/treasury.md

# what the Treasury pays, by security type, monthly
import requests, pandas as pd
u = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates"
     "?filter=security_desc:eq:Total%20Marketable&sort=-record_date&page[size]=24")
df = pd.DataFrame(requests.get(u, timeout=60).json()["data"])
print(df[["record_date", "security_desc", "avg_interest_rate_amt"]].head(12))
