# The corp-code map, once
# Source: OpenDART, https://opendart.fss.or.kr/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/opendart.md

# download the corp-code zip and build a ticker → corp_code table
import requests, zipfile, io, xml.etree.ElementTree as ET, pandas as pd
KEY = "YOUR_DART_KEY"
z = zipfile.ZipFile(io.BytesIO(requests.get("https://opendart.fss.or.kr/api/corpCode.xml?crtfc_key=" + KEY, timeout=120).content))
root = ET.fromstring(z.read(z.namelist()[0]))
df = pd.DataFrame([{c.tag: c.text for c in el} for el in root.findall("list")])
print(df[df.stock_code.str.strip() != ""].head())
