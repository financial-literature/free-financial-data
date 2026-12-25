# A company's annual income statement
# Source: OpenDART, https://opendart.fss.or.kr/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/opendart.md

# Samsung Electronics (corp_code 00126380), FY2025 annual report, consolidated
import requests, pandas as pd
KEY = "YOUR_DART_KEY"
u = ("https://opendart.fss.or.kr/api/fnlttSinglAcntAll.json?crtfc_key=" + KEY +
     "&corp_code=00126380&bsns_year=2025&reprt_code=11011&fs_div=CFS")
df = pd.DataFrame(requests.get(u, timeout=60).json()["list"])
print(df[df.sj_div == "IS"][["account_nm", "thstrm_amount"]].head(12))
