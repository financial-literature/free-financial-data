# This week's full report, one text file
# Source: CFTC Commitments of Traders, https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/cftc.md

# every market, latest week, from the plain-text file the CFTC posts each Friday
import pandas as pd
cols = ["market", "date_yymmdd", "date", "code", "exchange", "x1", "x2", "oi", "nc_long", "nc_short", "nc_spread", "c_long", "c_short"]
df = pd.read_csv("https://www.cftc.gov/dea/newcot/deafut.txt", header=None, usecols=range(13), names=cols)
df["net_spec"] = df.nc_long - df.nc_short
print(df.sort_values("net_spec")[["market", "oi", "net_spec"]].head(10))
