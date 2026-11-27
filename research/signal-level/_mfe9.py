
import zipfile,json,glob,sqlite3,pandas as pd
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"])
b["mfe"]=((b.open_rate-b.min_rate)/b.open_rate*100)
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
t["mfe"]=((t.open_rate-t.min_rate)/t.open_rate*100)
for name,x in (("LIVE",t),("REPLICA",b)):
    bad=x[x.close_profit< -0.10] if "close_profit" in x else x[x.profit_ratio<-0.10]
    pr="close_profit" if "close_profit" in x else "profit_ratio"
    bad=x[x[pr]<-0.10]
    print("%s: trades < -10%%: %d ; of them MFE>=3%%: %d (%.0f%%) ; MFE>=3%% mean exit %.2f%%"%(name,len(bad),(bad.mfe>=3).sum(),100*(bad.mfe>=3).mean() if len(bad) else 0,bad.loc[bad.mfe>=3,pr].mean()*100 if (bad.mfe>=3).any() else 0))
    ok=x[(x[pr]>0)]
    print("   winners MFE mean %.2f%% ; losers(<0) MFE mean %.2f%%"%((ok.mfe).mean(),x.loc[x[pr]<0,"mfe"].mean()))
