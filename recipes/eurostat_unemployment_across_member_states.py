# Unemployment across member states
# Source: Eurostat API, https://ec.europa.eu/eurostat/web/main/data/database
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eurostat.md

# monthly unemployment rate, seasonally adjusted, total, all countries
import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/une_rt_m/M.SA.TOTAL.PC_ACT.T."
     "?format=SDMX-CSV&lastTimePeriod=1")
df = pd.read_csv(u)
print(df[["geo", "TIME_PERIOD", "OBS_VALUE"]].sort_values("OBS_VALUE"))
