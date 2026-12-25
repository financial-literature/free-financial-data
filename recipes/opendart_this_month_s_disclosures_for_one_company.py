# This month's disclosures for one company
# Source: OpenDART, https://opendart.fss.or.kr/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/opendart.md

import requests, pandas as pd
KEY = "YOUR_DART_KEY"
u = ("https://opendart.fss.or.kr/api/list.json?crtfc_key=" + KEY +
     "&corp_code=00126380&bgn_de=20260801&end_de=20260908&page_count=100")
df = pd.DataFrame(requests.get(u, timeout=60).json()["list"])
print(df[["rcept_dt", "report_nm", "flr_nm"]])
