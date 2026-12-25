# Policy rates, several countries, one call
# Source: BIS Data Portal, https://data.bis.org/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/bis.md

# central bank policy rates, monthly, for the US, euro area, Japan and Korea
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CBPOL/1.0/M.US+XM+JP+KR?format=csv&startPeriod=2022-01"
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=120).text))
wide = df.pivot(index="TIME_PERIOD", columns="REF_AREA", values="OBS_VALUE")
print(wide.tail())
