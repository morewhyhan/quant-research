import json, zipfile, glob, os, pandas as pd
live = pd.read_csv("/tmp/live_trades.csv"); live["close_ts"]=pd.to_datetime(live.close_date); live=live.sort_values("close_ts")
z = zipfile.ZipFile(sorted(glob.glob("/mnt/d/crypto-data/bt_rep2/*.zip"), key=os.path.getmtime)[-1])
n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
S=json.loads(z.read(n))["strategy"]; S=S[list(S.keys())[0]]
bt=pd.DataFrame(S["trades"]).sort_values("close_timestamp"); bt["ts"]=pd.to_datetime(bt.close_timestamp,unit="ms",utc=True)

def curve(df, start, col, tcol):
    e=start*(1+df[col]).cumprod(); e=pd.concat([pd.Series([start]), e], ignore_index=True)
    return e
le=curve(live,288.74,"close_profit","close_ts"); be=curve(bt,1000,"profit_ratio","ts")
for nm,df,e,pc in [("LIVE",live,le,"close_profit"),("BT",bt,be,"profit_ratio")]:
    r=df[["pair",pc]].rename(columns={pc:"profit_ratio"}).reset_index(drop=True)
    print("== %s  worst 5:" % nm)
    for i in r.profit_ratio.nsmallest(5).index:
        print("   %-22s %7.2f pct   equity before %.1f after %.1f" % (r.pair[i], r.profit_ratio[i]*100, e.iloc[i], e.iloc[i+1]))
    # longest losing streak
    streak=0; mx=0
    for v in r.profit_ratio:
        streak = streak+1 if v<=0 else 0; mx=max(mx,streak)
    print("   longest losing streak: %d   total trades %d" % (mx, len(r)))
    # max loss in one trade as pct of equity at that time
    hits=[(r.pair[i], r.profit_ratio[i], e.iloc[i+1]/e.iloc[i]-1) for i in r.index]
    h=sorted(hits,key=lambda x:x[2])[:3]
    print("   worst equity hits:", ["%s %.1f%%"%(p,eq*100) for p,_,eq in h])
