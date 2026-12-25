# Sterling effective exchange rate
# Source: Bank of England Database, https://www.bankofengland.co.uk/boeapps/database/
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/boe.md

import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2015&Dateto=now"
     "&SeriesCodes=XUDLBK67&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
print(df.tail())
