import os, glob, zipfile, json, pandas as pd
D="/mnt/d/crypto-data/bt_nfi25maj"
for sub in sorted(os.listdir(D)):
    zs=sorted(glob.glob(os.path.join(D,sub,"backtest-result-*.zip")), key=os.path.getmtime)
    if not zs: print(sub,"no zip"); continue
    with zipfile.ZipFile(zs[-1]) as zf:
        jn=[n for n in zf.namelist() if n.endswith(".json") and "config" not in n][0]
        js=json.loads(zf.read(jn))
    v=list(js["strategy"].values())[0]
    tr=pd.DataFrame(v.get("trades",[]))
    print("== %-32s n=%3d ret=%+6.1f%% DD=%5.1f%% PF=%.3f win=%.1f%% avg=%+.3f%%"%(sub,v["total_trades"],100*v["profit_total"],100*v["max_drawdown_account"],v["profit_factor"],100*v["wins"]/max(1,v["total_trades"]),100*v["profit_mean"]))
    if len(tr):
        tr["is_short"]=tr["is_short"].astype(bool)
        for k,g in tr.groupby("is_short"):
            print("     %-5s n=%3d pnl=%+7.2f avg=%+.3f%%"%("short" if k else "long",len(g),g["profit_abs"].sum(),100*g["profit_ratio"].mean()))
        m=tr.copy(); m["mon"]=pd.to_datetime(m["close_date"]).dt.strftime("%m")
        print("     months:", {k:round(g["profit_abs"].sum(),1) for k,g in m.groupby("mon")})
        print("     pairs:", {k:round(g,1) for k,g in tr.groupby("pair")["profit_abs"].sum().round(1).sort_values(ascending=False).items()})