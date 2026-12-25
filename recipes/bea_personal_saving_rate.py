# Personal saving rate
# Source: BEA API, https://apps.bea.gov/api/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bea.md

# T20100 line 35 = personal saving as a percent of disposable income
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T20100&Frequency=M&Year=ALL&ResultFormat=JSON")
df = pd.DataFrame(requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"])
save = df[df.LineDescription.str.contains("Personal saving as a percentage", na=False)].set_index("TimePeriod")["DataValue"].astype(float)
print(save.tail(6))
