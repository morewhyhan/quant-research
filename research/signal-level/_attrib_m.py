import json,glob,os,zipfile,pandas as pd
def alltrades(tags):
    out=[]
    for tag in tags:
        fs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_v3m/{tag}/*.zip"),key=os.path.getmtime)
        if not fs: continue
        z=zipfile.ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
        d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
        t=pd.DataFrame(s["trades"])
        if len(t): out.append(t)
    return pd.concat(out,ignore_index=True)
p4=json.load(open("/mnt/d/crypto-data/pools4.json"))
for year,tags,key in [("2025",[f"y25M{i:02d}" for i in range(1,13)],"2025_nolook"),
                      ("2026",[f"y26M{i:02d}" for i in range(1,12)],"2026_nolook")]:
    t=alltrades(tags)
    static={p.replace("_USDT_USDT","") for p in p4[key]}
    t["base"]=t.pair.str.replace("/USDT:USDT","",regex=False)
    t["in_static"]=t.base.isin(static)
    g=t.groupby("in_static").agg(n=("profit_ratio","size"),sum=("profit_ratio","sum"),mean=("profit_ratio","mean"))
    print(f"== {year} 总笔数 {len(t)}  静态池内 {g.loc[True,'n'] if True in g.index else 0}")
    print(g.round(4))
    tt=t.groupby("base").agg(n=("profit_ratio","size"),s=("profit_ratio","sum")).sort_values("s",ascending=False)
    print("前5盈利币:"); print(tt.head(5).round(3).to_string())
    print("前5亏损币:"); print(tt.tail(5).round(3).to_string())
    print("非静态池币数",t.loc[~t.in_static,"base"].nunique(),"占笔数",round(100*(~t.in_static).mean(),1),"%")
