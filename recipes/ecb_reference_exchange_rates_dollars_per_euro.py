# Reference exchange rates: dollars per euro
# Source: ECB Data Portal, https://data.ecb.europa.eu/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/ecb.md

import pandas as pd
u = "https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?format=csvdata&startPeriod=2024-01-01"
df = pd.read_csv(u)
s = df.set_index(pd.to_datetime(df.TIME_PERIOD))["OBS_VALUE"]
print(s.tail())
