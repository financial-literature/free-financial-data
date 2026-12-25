# Yen per dollar, monthly average
# Source: BOJ Time-Series Data, https://www.stat-search.boj.or.jp/index_en.html
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/boj.md

# main time-series table fm08: foreign exchange rates, monthly
import pandas as pd
u = "https://www.stat-search.boj.or.jp/ssi/mtshtml/csv/fm08_m_1_en.csv"
df = pd.read_csv(u, skiprows=2)
df = df.rename(columns={df.columns[0]: "period"})
print(df.head(3)); print(df.tail(3))
