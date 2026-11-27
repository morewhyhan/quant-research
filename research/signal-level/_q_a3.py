import glob,os,json,pandas as pd,numpy as np
d="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2024_2025_mtf/futures"
rows=[]
for f in sorted(glob.glob(d+"/*-5m-futures.feather")):
    p=os.path.basename(f).replace("-5m-futures.feather","")
    x=pd.read_feather(f,columns=["date","close","volume"])
    x["qv"]=x.close*x.volume
    y=x.groupby(x.date.dt.year)["qv"].sum()
    rows.append({"pair":p,"v2024":y.get(2024,0.0),"v2025":y.get(2025,0.0),"n":len(x),"end":x.date.max()})
df=pd.DataFrame(rows).sort_values("v2024",ascending=False)
print("pairs",len(df))
print("2024 有数据", (df.v2024>0).sum(), "2025 有数据",(df.v2025>0).sum())
print("\n2024 top20:"); print(df.head(20).to_string(index=False,float_format=lambda v:f"{v/1e9:.1f}B"))
df.to_csv("/mnt/d/crypto-data/okx_yearvol.csv",index=False)
print("\n2025 top20:"); print(df.sort_values("v2025",ascending=False).head(20).to_string(index=False,float_format=lambda v:f"{v/1e9:.1f}B"))
