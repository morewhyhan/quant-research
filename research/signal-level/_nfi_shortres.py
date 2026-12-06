import os, glob, zipfile, json, pandas as pd
D="/mnt/d/crypto-data/bt_nfi_short"
for S in ("NFI_SHORT_AUTHORED","NFI_SHORT_MIRROR"):
    zs=sorted(glob.glob(os.path.join(D,S,"backtest-result-*.zip")), key=os.path.getmtime)
    with zipfile.ZipFile(zs[-1]) as zf:
        jn=[n for n in zf.namelist() if n.endswith(".json") and "config" not in n][0]
        js=json.loads(zf.read(jn))
    v=list(js["strategy"].values())[0]
    tr=pd.DataFrame(v.get("trades",[]))
    print("==",S,"n=%d pnl=%.2f ret=%.1f%% PF=%.3f DD=%.1f%% win=%.1f%% avg=%.3f%%"%(v["total_trades"],v["profit_total_abs"],100*v["profit_total"],v["profit_factor"],100*v["max_drawdown_account"],100*v["wins"]/max(1,v["total_trades"]),100*v["profit_mean"]))
    if len(tr):
        tr["is_short"]=tr["is_short"].astype(bool)
        for k,g in tr.groupby("is_short"):
            print("   %s n=%d pnl=%.2f avg=%.3f%%"%("short" if k else "long",len(g),g["profit_abs"].sum(),100*g["profit_ratio"].mean()))
        print("   exits:", {k:(len(g),round(g["profit_abs"].sum(),1)) for k,g in tr.groupby("exit_reason")})