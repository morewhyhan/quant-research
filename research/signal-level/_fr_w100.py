import glob, os, zipfile, json
import pandas as pd
d="/mnt/d/crypto-data/bt_bhist_w100"
frames=[]
for dd in sorted(glob.glob(d+"/M*")):
    zs=sorted(glob.glob(dd+"/backtest-result-*.zip"), key=os.path.getmtime)
    if not zs: continue
    z=zipfile.ZipFile(zs[-1]); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
    j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
    frames.append(pd.DataFrame(s["trades"]))
t=pd.concat(frames, ignore_index=True); t["close_date"]=pd.to_datetime(t.close_date, utc=True)
print("top100 2025: n=%d net=%+.1f stop=%d stop_pnl=%+.1f <=-13%%: %d  trailing_ev=%+.2f%%" % (
    len(t), t.profit_abs.sum(), (t.exit_reason=="stop_loss").sum(), t.profit_abs[t.exit_reason=="stop_loss"].sum(),
    (t.profit_ratio<=-0.13).sum(), t.profit_ratio[t.exit_reason=="trailing_stop_loss"].mean()*100))
