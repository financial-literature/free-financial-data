# List the available dataflows
# Source: IMF Data, https://data.imf.org/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/imf.md

# the new SDMX 2.1 API: what datasets exist
import requests, re
r = requests.get("https://api.imf.org/external/sdmx/2.1/dataflow", headers={"Accept": "application/vnd.sdmx.structure+xml;version=2.1"}, timeout=60)
flows = re.findall(r'<str:Dataflow[^>]*id="([^"]+)"[^>]*agencyID="([^"]+)"', r.text)
print(len(flows), "dataflows"); print(flows[:8])
