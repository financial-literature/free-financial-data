# Euro-area HICP, annual rate, as CSV
# Source: Eurostat API, https://ec.europa.eu/eurostat/web/main/data/database
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/eurostat.md

# SDMX 2.1 endpoint with a CSV format: HICP all-items annual rate, euro area
import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/prc_hicp_manr/M.RCH_A.CP00.EA"
     "?format=SDMX-CSV&startPeriod=2020-01")
df = pd.read_csv(u)
s = df.set_index(pd.PeriodIndex(df.TIME_PERIOD, freq="M").to_timestamp())["OBS_VALUE"]
print(s.tail(6))
