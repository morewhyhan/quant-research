
import sqlite3,zipfile,json,pandas as pd,numpy as np
c=sqlite3.connect("/tmp/v3.sqlite"); t=pd.read_sql("select * from trades where is_open=0",c)
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"]); b["od"]=pd.to_datetime(b.open_date,utc=True)
b=b[(b.od>="2026-07-07")&(b.od<"2026-11-15")].copy()
def rep(x,label,pr):
    print("=== %s  n=%d  mean %+.3f%%  median %+.3f%%  sum_ratio %+.1f"%(label,len(x),x[pr].mean()*100,x[pr].median()*100,x[pr].sum()*100))
    top=x.nlargest(30,pr)[pr].sum()*100
    print("   top30 sum %+.0f pp (%.0f%% of gross profit) ; worst30 %+.0f pp"%(top, 100*top/x.loc[x[pr]>0,pr].sum()*100, x.nsmallest(30,pr)[pr].sum()*100))
rep(t,"LIVE v3","close_profit")
rep(b,"F40 window","profit_ratio")
print()
print("LIVE duration h: mean %.2f med %.2f"%(((pd.to_datetime(t.close_date,format="mixed",utc=True)-pd.to_datetime(t.open_date,format="mixed",utc=True)).dt.total_seconds()/3600).mean(),
 ((pd.to_datetime(t.close_date,format="mixed",utc=True)-pd.to_datetime(t.open_date,format="mixed",utc=True)).dt.total_seconds()/3600).median()))
dur=(b.close_date.astype("datetime64[ns, UTC]") if False else (pd.to_datetime(b.close_date,utc=True)-b.od))
print("F40 duration h: mean %.2f med %.2f"%((dur.dt.total_seconds()/3600).mean(),(dur.dt.total_seconds()/3600).median()))
print()
print("reason share LIVE vs F40:")
a=t.exit_reason.value_counts(normalize=True).mul(100).round(1)
bb=b.exit_reason.value_counts(normalize=True).mul(100).round(1)
cmp=pd.concat([a.rename("live%"),bb.rename("f40%")],axis=1).fillna(0)
print(cmp.to_string())
