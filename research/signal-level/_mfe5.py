
import zipfile,pandas as pd,json
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
f=zipfile.ZipFile(z)
d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]
st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
t=pd.DataFrame(st["trades"])
t["od"]=pd.to_datetime(t.open_date,utc=True)
t=t[(t.od>="2026-07-07")&(t.od<"2026-11-15")].copy()
print("window trades",len(t))
for r,g in t.groupby("exit_reason"):
    b=g.min_rate.where(g.is_short==1,g.max_rate)
    m=((g.open_rate-b)/g.open_rate*100).where(g.is_short==1,(b-g.open_rate)/g.open_rate*100)
    print("%-22s n=%3d exit %+.2f%% MFE %+.2f%% med %+.2f%% giveback %5.2fpp stake %6.1f"%(
        r,len(g),g.profit_ratio.mean()*100,m.mean(),m.median(),(m-g.profit_ratio*100).mean(),g.stake_amount.mean()))
