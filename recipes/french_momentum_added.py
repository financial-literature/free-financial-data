# Momentum, added
# Source: Kenneth French Data Library, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
# Not part of our weekly check. Try it before you rely on it.
# Licence of the data: see ../sources/french.md

import pandas as pd, io, zipfile, requests
def ff(name):
    z = zipfile.ZipFile(io.BytesIO(requests.get(f"https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{name}_CSV.zip", timeout=60).content))
    t = z.read(z.namelist()[0]).decode("latin-1").replace("\r\n", "\n")
    d = pd.read_csv(io.StringIO(t.split("\n\n")[1]), index_col=0)
    d.index = pd.to_datetime(d.index.astype(str).str.strip(), format="%Y%m"); return d
df = ff("F-F_Research_Data_Factors").join(ff("F-F_Momentum_Factor"), how="inner")
print(df.tail())
