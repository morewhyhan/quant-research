import pandas as pd,glob,os
B="/mnt/d/crypto-data/binance-um-5m/futures"
rows=[]
for f in glob.glob(B+"/*-5m-futures.feather"):
    b=os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
    try: df=pd.read_feather(f,columns=["date","close"])
    except Exception: continue
    if not len(df): continue
    d=pd.to_datetime(df.date)
    rows.append((b,d.iloc[0],d.iloc[-1],float(df.close.iloc[0]),float(df.close.iloc[-1])))
df=pd.DataFrame(rows,columns=["base","first","last","c0","c1"])
print("数据整体最后日期中位",df["last"].median())
df["listed25"]=(df["first"]>="2025-01-01")&(df["first"]<"2026-01-01")
df["dead"]=df["last"]<"2026-08-01"
nl=df[df.listed25]
print("2025 新上",len(nl),"其中已退市",nl.dead.sum())
gone=nl[nl.dead].copy(); gone["r"]=gone.c1/gone.c0-1
alive=nl[~nl.dead].copy(); alive["r"]=alive.c1/alive.c0-1
print("退市币 上市→退市 收益 中位 %.1f%% 均值 %.1f%%"%(gone.r.median()*100,gone.r.mean()*100))
print("存活币 上市→2026-10 收益 中位 %.1f%% 均值 %.1f%%"%(alive.r.median()*100,alive.r.mean()*100))
print("2025 全部新上币 中位 %.1f%%"%(nl.assign(r=nl.c1/nl.c0-1).r.median()*100))
