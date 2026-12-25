# Cboe index data

The VIX and its family, as daily CSVs from the exchange that computes them.

- **Published by:** Cboe Global Markets
- **Site:** <https://www.cboe.com/tradable_products/vix/vix_historical_data/>
- **Documentation:** <https://www.cboe.com/us/indices/dashboard/VIX/>
- **Covers:** United States, global; volatility, options
- **History from:** 1990
- **Cost and limits:** No key · static CSV files
- **Key:** no
- **Formats:** csv
- **Last check:** code ran, 2026-12-19

## When to use it

When you need the volatility index from the source that computes it, with the full history since 1990, or its siblings (VIX9D, VIX3M, VVIX, SKEW) to read the term structure.

**Not for:** Option chains and implied vols by strike (a broker or a paid feed), realised volatility (compute it from prices), anything intraday.

## Before you trust the number

**Units.** Annualised implied volatility in percent — a VIX of 20 means the S&P 500 is priced to move about 20% over a year, or about 1.3% a day (20 ÷ √252).

**Revisions.** Not revised. The methodology changed in 2003 and 2014; the pre-2003 history is a back-cast under the newer method.

**Traps**

- Dates in the CSV are MM/DD/YYYY — parse with a format string.
- VIX is a level, not a return: compare regimes (below 15, 15–25, above 30), do not difference it.
- Spot VIX is not tradable; the futures curve (contango or backwardation) is the second thing to read.

## Series to start with

| Series | Question it answers | Region |
|---|---|---|
| `VIX_History` | How scared is the market? | United States |
| `VIX9D_History` | Is short-dated fear spiking? | United States |
| `VIX3M_History` | Is the vol curve inverted? | United States |
| `VVIX_History` | How volatile is the VIX itself? | United States |

## Code

### VIX since 1990, with regimes

File: [`recipes/cboe_vix_since_1990_with_regimes.py`](../recipes/cboe_vix_since_1990_with_regimes.py). Run by our weekly check, last without a fault on 2026-12-19.

```python
import pandas as pd
u = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
df = pd.read_csv(u, parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")
vix = df["CLOSE"]
print(vix.tail(), "\nabove 30 on", (vix > 30).sum(), "days of", len(vix))
```

**Google Sheets:** =IMPORTDATA("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv")

**How to read it:** Days above 30 cluster in a handful of episodes (2008, 2020, 2022). The median sits near 17–18; a reading in the low teens is calm, not 'complacent' by itself.

### The term structure: 9-day, 30-day, 3-month

File: [`recipes/cboe_the_term_structure_9_day_30_day_3_month.py`](../recipes/cboe_the_term_structure_9_day_30_day_3_month.py). Not part of our weekly check. Try it before you rely on it.

```python
import pandas as pd
base = "https://cdn.cboe.com/api/global/us_indices/daily_prices/"
parts = {k: pd.read_csv(base + f + ".csv", parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")["CLOSE"] for k, f in
         {"9d": "VIX9D_History", "30d": "VIX_History", "3m": "VIX3M_History"}.items()}
ts = pd.DataFrame(parts).dropna()
ts["inverted"] = ts["9d"] > ts["3m"]
print(ts.tail())
```

**Google Sheets:** Three =IMPORTDATA calls and a VLOOKUP on the date.

**How to read it:** Short-dated above long-dated (inverted) is the stress signature; it usually resolves within weeks.

### VIX against the S&P 500's realised volatility

File: [`recipes/cboe_vix_against_the_s_p_500_s_realised_volatility.py`](../recipes/cboe_vix_against_the_s_p_500_s_realised_volatility.py). Not part of our weekly check. Try it before you rely on it.

```python
# implied (VIX) vs realised (21-day, annualised) using FRED for the index (SP500, last ten years)
import pandas as pd, numpy as np
vix = pd.read_csv("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv", parse_dates=["DATE"], date_format="%m/%d/%Y").set_index("DATE")["CLOSE"]
spx = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500", parse_dates=[0], index_col=0, na_values=".").iloc[:, 0].dropna()
rv = np.log(spx).diff().rolling(21).std() * np.sqrt(252) * 100
print(pd.DataFrame({"VIX": vix, "realised": rv}).dropna().tail())
```

**Google Sheets:** Same two IMPORTDATA calls and a rolling STDEV column.

**How to read it:** VIX usually sits above realised (the variance premium). Realised above implied is the surprise state.

## Licence of the data

Cboe data terms: free for personal and research use; redistribution of the index values requires a licence.

---

[All sources](../README.md) · [This source on the web, with comparisons](https://financialliterature.com/data/cboe/)
