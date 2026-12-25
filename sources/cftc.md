# CFTC Commitments of Traders

Who is long and who is short every futures market, weekly, since 1986.

- **Published by:** US Commodity Futures Trading Commission
- **Site:** <https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm>
- **Documentation:** <https://publicreporting.cftc.gov/>
- **Covers:** United States, global; positioning, commodities, fx, rates
- **History from:** 1986
- **Cost and limits:** No key · Socrata API, 1,000 rows per page by default
- **Key:** Optional free Socrata app token lifts the rate limit.
- **Formats:** json, csv, txt
- **Last check:** had a problem, 2026-12-19

## When to use it

When you want to know positioning rather than price — how long the funds are, whether commercials are hedging the other way, and how today compares with the history of that market. The Tuesday snapshot is released Friday.

**Not for:** Anything intraday or daily (the report is weekly and three days stale), options positioning by strike, equities that do not trade as futures.

## Before you trust the number

**Units.** Contracts, by trader category. Legacy report: commercial, non-commercial, non-reportable. Disaggregated: producer, swap dealer, managed money, other. Net = long − short.

**Revisions.** Rare corrections are republished with a note; the history is stable.

**Traps**

- Contract sizes differ across markets — compare net positions to open interest or to their own history, not across markets in contracts.
- 'Non-commercial' is not 'hedge funds' exactly; the disaggregated report's 'managed money' is closer.
- Market names change over time (e.g. 'E-MINI S&P 500' vs 'S&P 500 Consolidated'); filter on the market code.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `6dca-aqww · 043602` | How are funds positioned in 10-year Treasuries? | United States |
| `6dca-aqww · 088691` | Is gold crowded? | global |
| `6dca-aqww · 097741` | How is the yen positioned? | Japan |
| `6dca-aqww · 13874A` | Positioning in S&P 500 futures | United States |

## Code

### Net speculative position in one market

File: [`recipes/cftc_net_speculative_position_in_one_market.py`](../recipes/cftc_net_speculative_position_in_one_market.py). Part of our weekly check; it had a problem on 2026-12-19.

```python
# legacy futures-only report via the Socrata API: 10-year Treasury note, net non-commercial
import requests, pandas as pd
u = ("https://publicreporting.cftc.gov/resource/6dca-aqww.json?$where=cftc_contract_market_code='043602'"
     "&$order=report_date_as_yyyy_mm_dd%20DESC&$limit=104")
df = pd.DataFrame(requests.get(u, timeout=60).json())
df["date"] = pd.to_datetime(df.report_date_as_yyyy_mm_dd)
df["net_spec"] = df.noncomm_positions_long_all.astype(int) - df.noncomm_positions_short_all.astype(int)
print(df.set_index("date")[["market_and_exchange_names", "net_spec", "open_interest_all"]].head(8))
```

**Google Sheets:** =IMPORTDATA("https://publicreporting.cftc.gov/resource/6dca-aqww.csv?$where=cftc_contract_market_code='043602'&$limit=500")

**How to read it:** Net as a share of open interest, and where that sits in its own 3-year range, is the readable number. A record short in Treasuries was the 2023 story.

### This week's full report, one text file

File: [`recipes/cftc_this_week_s_full_report_one_text_file.py`](../recipes/cftc_this_week_s_full_report_one_text_file.py). Not part of our weekly check. Try it before you rely on it.

```python
# every market, latest week, from the plain-text file the CFTC posts each Friday
import pandas as pd
cols = ["market", "date_yymmdd", "date", "code", "exchange", "x1", "x2", "oi", "nc_long", "nc_short", "nc_spread", "c_long", "c_short"]
df = pd.read_csv("https://www.cftc.gov/dea/newcot/deafut.txt", header=None, usecols=range(13), names=cols)
df["net_spec"] = df.nc_long - df.nc_short
print(df.sort_values("net_spec")[["market", "oi", "net_spec"]].head(10))
```

**Google Sheets:** =IMPORTDATA("https://www.cftc.gov/dea/newcot/deafut.txt")

**How to read it:** The extremes at the top and bottom of the sorted list are the crowded trades of the week.

### Managed money in the disaggregated report

File: [`recipes/cftc_managed_money_in_the_disaggregated_report.py`](../recipes/cftc_managed_money_in_the_disaggregated_report.py). Not part of our weekly check. Try it before you rely on it.

```python
# disaggregated futures-only (dataset 72hh-3qpy): managed-money net in gold (088691)
import requests, pandas as pd
u = ("https://publicreporting.cftc.gov/resource/72hh-3qpy.json?$where=cftc_contract_market_code='088691'"
     "&$order=report_date_as_yyyy_mm_dd%20DESC&$limit=156")
df = pd.DataFrame(requests.get(u, timeout=60).json())
df["date"] = pd.to_datetime(df.report_date_as_yyyy_mm_dd)
df["mm_net"] = df.m_money_positions_long_all.astype(int) - df.m_money_positions_short_all.astype(int)
print(df.set_index("date")["mm_net"].head(8))
```

**Google Sheets:** Same pattern with dataset 72hh-3qpy.

**How to read it:** Managed money is the trend-follower category; producers lean the other way by construction.

## Licence of the data

US government work, public domain.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/cftc/)
