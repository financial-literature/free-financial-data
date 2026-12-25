# Real GDP growth by quarter
# Source: SingStat Table Builder API, https://tablebuilder.singstat.gov.sg/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/singstat.md

# table M014811: GDP at 2015 prices, quarterly, year-on-year growth
import requests, pandas as pd
u = "https://tablebuilder.singstat.gov.sg/api/table/tabledata/M014811?seriesNoORrowNo=1&limit=40"
j = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
df = pd.DataFrame(j["Data"]["row"][0]["columns"])
print(df.tail(8))
