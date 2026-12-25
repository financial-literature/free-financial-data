# Euro-area inflation, monthly, as a rate
# Source: ECB Data Portal, https://data.ecb.europa.eu/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/ecb.md

# HICP all-items, annual rate of change, euro area (already a rate)
import pandas as pd
u = "https://data-api.ecb.europa.eu/service/data/ICP/M.U2.N.000000.4.ANR?format=csvdata&startPeriod=2015-01"
df = pd.read_csv(u)
s = df.set_index(pd.PeriodIndex(df.TIME_PERIOD, freq="M").to_timestamp())["OBS_VALUE"]
print(s.tail(6))
