import json, zipfile, glob
for p in ["/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"]:
    z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    S=json.loads(z.read(n))["strategy"]; k=list(S.keys())[0]; d=S[k]
    print(p.split("/")[-1], n)
    print(" keys:", list(d.keys()))
    for kk in ["daily_profit","equity","daily_profit_abs"]:
        if kk in d: print("  ",kk,"len",len(d[kk]),"head",d[kk][:2])
    print("  timerange-ish: first trade", d["trades"][0]["open_date"], "last", d["trades"][-1]["close_date"])
