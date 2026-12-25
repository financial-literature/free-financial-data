# Net speculative position in one market
# Source: CFTC Commitments of Traders, https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
# Part of our weekly check; it had a problem on 2026-12-19.
# Licence of the data: see ../sources/cftc.md

# legacy futures-only report via the Socrata API: 10-year Treasury note, net non-commercial
import requests, pandas as pd
u = ("https://publicreporting.cftc.gov/resource/6dca-aqww.json?$where=cftc_contract_market_code='043602'"
     "&$order=report_date_as_yyyy_mm_dd%20DESC&$limit=104")
df = pd.DataFrame(requests.get(u, timeout=60).json())
df["date"] = pd.to_datetime(df.report_date_as_yyyy_mm_dd)
df["net_spec"] = df.noncomm_positions_long_all.astype(int) - df.noncomm_positions_short_all.astype(int)
print(df.set_index("date")[["market_and_exchange_names", "net_spec", "open_interest_all"]].head(8))
