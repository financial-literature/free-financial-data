# OPR decisions by year
# Source: BNM OpenAPI, https://apikijangportal.bnm.gov.my/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/bnm.md

import requests, pandas as pd
H = {"Accept": "application/vnd.BNM.API.v1+json"}
rows = []
for y in range(2020, 2027):
    rows += requests.get(f"https://api.bnm.gov.my/public/opr/year/{y}", headers=H, timeout=30).json().get("data", [])
df = pd.DataFrame(rows)
print(df[["date", "change_in_opr", "new_opr_level"]])
