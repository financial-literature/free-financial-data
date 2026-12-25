# Industry portfolios
# Source: Kenneth French Data Library, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/french.md

import pandas as pd, io, zipfile, requests
u = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/12_Industry_Portfolios_CSV.zip"
z = zipfile.ZipFile(io.BytesIO(requests.get(u, timeout=60).content))
t = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
df = pd.read_csv(io.StringIO(t.split("\n\n")[1]), index_col=0)
print(df.tail())
