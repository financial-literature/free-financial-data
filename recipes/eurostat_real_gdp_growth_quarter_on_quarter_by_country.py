# Real GDP growth, quarter on quarter, by country
# Source: Eurostat API, https://ec.europa.eu/eurostat/web/main/data/database
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/eurostat.md

import pandas as pd
u = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/namq_10_gdp/Q.CLV_PCH_PRE.SCA.B1GQ."
     "?format=SDMX-CSV&lastTimePeriod=2")
df = pd.read_csv(u)
print(df.pivot(index="geo", columns="TIME_PERIOD", values="OBS_VALUE").dropna())
