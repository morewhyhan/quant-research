import io, zipfile, requests, pandas as pd
u="https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2025-01.zip"
r=requests.get(u, timeout=30); print("HTTP", r.status_code, len(r.content))
z=zipfile.ZipFile(io.BytesIO(r.content)); n=z.namelist()[0]
df=pd.read_csv(io.BytesIO(z.read(n)))
print("file",n,"rows",len(df)); print(df.head(3).to_string()); print(df.columns.tolist())
