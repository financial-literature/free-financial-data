# Bank Rate history as CSV
# Source: Bank of England Database, https://www.bankofengland.co.uk/boeapps/database/
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/boe.md

# official Bank Rate, daily (steps), since 2010
import requests, pandas as pd, io
H = {"User-Agent": "Your Name your@email.com"}   # identify yourself; generic script user-agents are refused
u = ("https://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2010&Dateto=now"
     "&SeriesCodes=IUDBEDR&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
df = pd.read_csv(io.StringIO(requests.get(u, headers=H, timeout=30).text))
s = df.set_index(pd.to_datetime(df.DATE, format="%d %b %Y"))["IUDBEDR"]
print(s.drop_duplicates().tail(8))    # only the changes
