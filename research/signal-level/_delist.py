import pandas as pd,glob,os
B="/mnt/d/crypto-data/binance-um-5m/futures"
fs=glob.glob(B+"/*-5m-futures.feather")
print("symbols",len(fs))
rows=[]
for f in fs:
    b=os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
    try:
        df=pd.read_feather(f,columns=["date","close"])
    except Exception: continue
    if not len(df): continue
    d=pd.to_datetime(df.date)
    rows.append((b,d.iloc[0],d.iloc[-1],len(df),float(df.close.iloc[0]),float(df.close.iloc[-1])))
df=pd.DataFrame(rows,columns=["base","first","last","n","c0","c1"])
df["listed25"]=(df["first"]>="2025-01-01")&(df["first"]<"2026-01-01")
dl=df[(df["last"]<"2026-11-01")]
print("总币",len(df),"2025 新上",df.listed25.sum(),"已下架(最后数据<2026-11)",len(dl))
nl=df[df.listed25]
print("2025 新上币中已下架:",(nl["last"]<"2026-11-01").sum(),"/",len(nl))
gone=nl[nl["last"]<"2026-11-01"].copy()
gone["r"]=gone.c1/gone.c0-1
print("这些退市币 从上市到退市 收益中位 %.1f%%  平均 %.1f%%" % (gone.r.median()*100, gone.r.mean()*100))
alive=nl[nl["last"]>="2026-11-01"].copy(); alive["r"]=alive.c1/alive.c0-1
print("仍存活的新上币 收益中位 %.1f%%" % (alive.r.median()*100))
