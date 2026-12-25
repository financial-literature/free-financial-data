# Today's whole yield curve
# Source: US Treasury data, https://home.treasury.gov/resource-center/data-chart-center/interest-rates/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/treasury.md

# every maturity, every business day this year
import pandas as pd
u = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all"
     "?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv")
df = pd.read_csv(u, index_col="Date", parse_dates=True).sort_index()
print(df.iloc[-1].dropna())      # the latest curve, 1 Mo → 30 Yr
