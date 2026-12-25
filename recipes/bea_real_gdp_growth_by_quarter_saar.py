# Real GDP growth by quarter (SAAR)
# Source: BEA API, https://apps.bea.gov/api/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bea.md

# T10101 line 1 = real GDP, percent change from preceding period, annualised
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T10101&Frequency=Q&Year=ALL&ResultFormat=JSON")
rows = requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"]
df = pd.DataFrame(rows)
gdp = df[df.LineNumber == "1"].set_index("TimePeriod")["DataValue"].astype(float)
print(gdp.tail(8))
