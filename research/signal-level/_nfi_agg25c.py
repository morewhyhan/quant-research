import os, sys, glob, zipfile, json, pandas as pd
D=sys.argv[1]
rows=[]; frames=[]
for m in range(1,13):
    zs=sorted(glob.glob(os.path.join(D,"M%02d"%m,"backtest-result-*.zip")), key=os.path.getmtime)
    if not zs:
        print("M%02d NO ZIP"%m); continue
    with zipfile.ZipFile(zs[-1]) as zf:
        jn=[n for n in zf.namelist() if n.endswith(".json") and "config" not in n][0]
        js=json.loads(zf.read(jn))
    v=list(js["strategy"].values())[0]
    tr=pd.DataFrame(v.get("trades",[]))
    rows.append((m,v["total_trades"],v["profit_total_abs"],100*v["profit_total"],v["profit_factor"],100*v["max_drawdown_account"]))
    if len(tr): frames.append(tr)
tot=0.0
print("%-3s %5s %9s %8s %6s %7s"%("mon","n","pnl","ret%","PF","DD%"))
for r in rows:
    print("%02d  %5d %9.2f %7.1f%% %6.3f %6.1f%%"%r); tot+=r[2]
print("sum pnl %.2f -> equity %.2f (%.1f%%)"%(tot,1000+tot,100*tot/1000))
tr=pd.concat(frames,ignore_index=True) if frames else pd.DataFrame()
if len(tr):
    tr["cd"]=pd.to_datetime(tr["close_date"]); tr=tr.sort_values("cd").reset_index(drop=True)
    eq=1000+tr["profit_abs"].cumsum(); peak=eq.cummax(); dd=(1-eq/peak).max()*100
    is_s=tr["is_short"].astype(bool)
    print("trades %d  win%% %.1f  avg%% %+.3f  maxDD %.2f%%  final %.2f"%(len(tr),100*(tr["profit_abs"]>0).mean(),100*tr["profit_ratio"].mean(),dd,eq.iloc[-1]))
    for k,g in tr.groupby(is_s):
        print("  %-5s n=%4d pnl=%+8.2f avg=%+.3f%%"%("short" if k else "long",len(g),g["profit_abs"].sum(),100*g["profit_ratio"].mean()))
    print("  exits:", {k:(len(g),round(g["profit_abs"].sum(),1)) for k,g in tr.groupby("exit_reason")})
    print("  pairs:", tr.groupby("pair")["profit_abs"].sum().round(1).sort_values(ascending=False).head(6).to_dict())