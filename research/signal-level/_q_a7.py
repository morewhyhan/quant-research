import glob,os,json,pandas as pd,numpy as np
FUT="/mnt/d/crypto-data/binance-um-5m/futures"
cache="/mnt/d/crypto-data/bin_yearvol.csv"
rows=[]
for f in glob.glob(FUT+"/*-5m-futures.feather"):
    sym=os.path.basename(f).split("-")[0]
    if not sym.endswith("_USDT_USDT"): continue
    base=sym.replace("_USDT_USDT","")
    try: x=pd.read_feather(f,columns=["date","close","volume"])
    except Exception: continue
    if not len(x): continue
    x["qv"]=x.close*x.volume
    y=x.groupby(x.date.dt.year)["qv"].sum()
    rows.append({"base":base,"v2024":y.get(2024,np.nan),"v2025":y.get(2025,np.nan),"v2026":y.get(2026,np.nan),"rows":len(x)})
df=pd.DataFrame(rows)
df.to_csv(cache,index=False)
print("symbols",len(df),"有2024",df.v2024.notna().sum(),"有2025",df.v2025.notna().sum())
print(df.sort_values("v2024",ascending=False).head(12).to_string(index=False,float_format=lambda v:f"{v/1e9:.0f}B"))
