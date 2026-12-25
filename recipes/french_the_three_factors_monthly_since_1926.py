# The three factors, monthly, since 1926
# Source: Kenneth French Data Library, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
# Run by our weekly check, last without a fault on 2026-12-19.
# Licence of the data: see ../sources/french.md

import pandas as pd, io, zipfile, requests
u = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"
z = zipfile.ZipFile(io.BytesIO(requests.get(u, timeout=60).content))
text = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
block = text.split("\n\n")[1]                      # the monthly block after the description
df = pd.read_csv(io.StringIO(block), index_col=0)
df.index = pd.to_datetime(df.index.astype(str), format="%Y%m")
print(df.tail())
