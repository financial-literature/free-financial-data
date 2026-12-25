# Debt to the penny
# Source: US Treasury data, https://home.treasury.gov/resource-center/data-chart-center/interest-rates/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/treasury.md

# total public debt outstanding, daily
import requests, pandas as pd
u = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny"
     "?sort=-record_date&page[size]=10")
df = pd.DataFrame(requests.get(u, timeout=60).json()["data"])
print(df[["record_date", "tot_pub_debt_out_amt"]])
