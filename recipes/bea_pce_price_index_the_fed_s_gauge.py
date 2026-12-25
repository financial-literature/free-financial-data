# PCE price index, the Fed's gauge
# Source: BEA API, https://apps.bea.gov/api/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/bea.md

# T20804 = PCE price indexes, monthly; line 1 headline, line 25 core (ex food and energy)
import requests, pandas as pd
KEY = "YOUR_BEA_KEY"
u = ("https://apps.bea.gov/api/data/?&UserID=" + KEY + "&method=GetData&DataSetName=NIPA"
     "&TableName=T20804&Frequency=M&Year=ALL&ResultFormat=JSON")
df = pd.DataFrame(requests.get(u, timeout=60).json()["BEAAPI"]["Results"]["Data"])
pce = df[df.LineNumber == "1"].set_index("TimePeriod")["DataValue"].astype(float)
pce.index = pd.to_datetime(pce.index, format="%YM%m")
print((pce.pct_change(12) * 100).dropna().tail(6).round(2))
