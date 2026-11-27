
import pandas as pd, zipfile, json
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
zf=zipfile.ZipFile(z)
name=[n for n in zf.namelist() if n.endswith(".json") and "config" not in n][0]
d=json.loads(zf.read(name))
t=pd.DataFrame(d["trades"])
t["od"]=pd.to_datetime(t.open_date,utc=True)
t=t[(t.od>="2026-07-07")&(t.od<"2026-11-15")]
tr=t[t.exit_reason=="trailing_stop_loss"]
best = tr.min_rate.where(tr.is_short==1, tr.max_rate)
mfe = ((tr.open_rate-best)/tr.open_rate*100).where(tr.is_short==1, (best-tr.open_rate)/tr.open_rate*100)
print("F40 2026-07-07~11-14: total %d, trailing %d"%(len(t),len(tr)))
print("trailing exit mean %+.2f%% MFE mean %+.2f%% med %+.2f%% giveback %.2f pp"%(tr.close_profit.mean()*100, mfe.mean(), mfe.median(), (mfe-tr.close_profit*100).mean()))
for r,g in t.groupby("exit_reason"):
    b = g.min_rate.where(g.is_short==1, g.max_rate)
    m = ((g.open_rate-b)/g.open_rate*100).where(g.is_short==1,(b-g.open_rate)/g.open_rate*100)
    print("%-22s n=%3d exit %+.2f%% MFE %+.2f%% stake %6.1f"%(r,len(g),g.close_profit.mean()*100,m.mean(),g.stake_amount.mean()))
