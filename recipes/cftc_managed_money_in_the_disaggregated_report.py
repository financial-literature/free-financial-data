# Managed money in the disaggregated report
# Source: CFTC Commitments of Traders, https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/cftc.md

# disaggregated futures-only (dataset 72hh-3qpy): managed-money net in gold (088691)
import requests, pandas as pd
u = ("https://publicreporting.cftc.gov/resource/72hh-3qpy.json?$where=cftc_contract_market_code='088691'"
     "&$order=report_date_as_yyyy_mm_dd%20DESC&$limit=156")
df = pd.DataFrame(requests.get(u, timeout=60).json())
df["date"] = pd.to_datetime(df.report_date_as_yyyy_mm_dd)
df["mm_net"] = df.m_money_positions_long_all.astype(int) - df.m_money_positions_short_all.astype(int)
print(df.set_index("date")["mm_net"].head(8))
