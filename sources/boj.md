# BOJ Time-Series Data

Japan's policy rate, JGB yields, yen and money — as table CSVs from the Bank of Japan.

- **Published by:** Bank of Japan
- **Site:** <https://www.stat-search.boj.or.jp/index_en.html>
- **Documentation:** <https://www.stat-search.boj.or.jp/info/guide_en.html>
- **Covers:** Japan; rates, macro, fx, money
- **History from:** 1970s
- **Cost and limits:** No key · table CSVs, no published limit
- **Key:** no
- **Formats:** csv, browser
- **Last check:** code ran, 2026-12-19

## When to use it

For Japan's monetary picture from the source: the uncollateralised call rate, JGB yields the BOJ publishes, yen exchange rates, money stock, bank lending. Each 'main time-series' table has a stable CSV URL.

**Not for:** Japanese CPI, GDP and jobs (e-Stat, the Statistics Bureau), stock indices (Nikkei Indexes), anything intraday.

## Before you trust the number

**Units.** Rates in percent; yen per dollar for FX; money stock in ¥100 million. Monthly tables are monthly averages unless the title says end-of-month.

**Revisions.** Money stock and lending are revised; rates and FX are not.

**Traps**

- Two header rows and a title row above the data — skiprows and name the columns yourself.
- Some tables use Japanese fiscal periods (April–March); check the date column format.
- Table ids look like fm08_m_1_en; the site's 'main time-series statistics' page lists them.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `fm08_m_1` | Yen per dollar, monthly average | Japan |
| `ir01_m_1` | What is the BOJ's overnight rate? | Japan |
| `ir01_m_1 · JGB 10y` | Where is the 10-year JGB yield? | Japan |
| `md01_m_1` | Is Japan's money stock growing? | Japan |

## Code

### Yen per dollar, monthly average

File: [`recipes/boj_yen_per_dollar_monthly_average.py`](../recipes/boj_yen_per_dollar_monthly_average.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
# main time-series table fm08: foreign exchange rates, monthly
import pandas as pd
u = "https://www.stat-search.boj.or.jp/ssi/mtshtml/csv/fm08_m_1_en.csv"
df = pd.read_csv(u, skiprows=2)
df = df.rename(columns={df.columns[0]: "period"})
print(df.head(3)); print(df.tail(3))
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Monthly averages smooth the intervention days; for a specific date use the daily table (fm08_d) or FRED's DEXJPUS.

### The call rate and JGB yields

File: [`recipes/boj_the_call_rate_and_jgb_yields.py`](../recipes/boj_the_call_rate_and_jgb_yields.py). Not part of our weekly check. Try it before you rely on it.

```python
# main time-series table ir01: interest rates, monthly
import pandas as pd
u = "https://www.stat-search.boj.or.jp/ssi/mtshtml/csv/ir01_m_1_en.csv"
df = pd.read_csv(u, skiprows=2)
print(df.tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** The uncollateralised overnight call rate is the policy instrument; a move from 0.1 to 0.25 in 2024 was the first hike in seventeen years.

### Money stock and bank lending

File: [`recipes/boj_money_stock_and_bank_lending.py`](../recipes/boj_money_stock_and_bank_lending.py). Not part of our weekly check. Try it before you rely on it.

```python
# main time-series table md01: money stock; md02: loans and discounts
import pandas as pd
u = "https://www.stat-search.boj.or.jp/ssi/mtshtml/csv/md01_m_1_en.csv"
df = pd.read_csv(u, skiprows=2)
print(df.tail())
```

**Google Sheets:** =IMPORTDATA with the same URL.

**How to read it:** Year-on-year growth is the readable number; the level is in ¥100 million and dwarfs everything.

## Licence of the data

Free to copy with credit to the Bank of Japan, but not for commercial purposes without asking the Bank first; check individual tables for third-party data.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/boj/)
