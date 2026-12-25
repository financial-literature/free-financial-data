# Money stock and bank lending
# Source: BOJ Time-Series Data, https://www.stat-search.boj.or.jp/index_en.html
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/boj.md

# main time-series table md01: money stock; md02: loans and discounts
import pandas as pd
u = "https://www.stat-search.boj.or.jp/ssi/mtshtml/csv/md01_m_1_en.csv"
df = pd.read_csv(u, skiprows=2)
print(df.tail())
