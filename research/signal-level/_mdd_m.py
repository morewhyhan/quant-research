import json,glob,os,zipfile,pandas as pd,numpy as np
def alltrades(tags):
    out=[]
    for tag in tags:
        fs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_v3m/{tag}/*.zip"),key=os.path.getmtime)
        if not fs: continue
        z=zipfile.ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
        d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
        t=pd.DataFrame(s["trades"])
        if len(t): out.append(t)
    return pd.concat(out,ignore_index=True).sort_values("close_timestamp")
for year,tags in [("2025",[f"y25M{i:02d}" for i in range(1,13)]),("2026",[f"y26M{i:02d}" for i in range(1,12)])]:
    t=alltrades(tags)
    eq=np.cumprod(1+t.profit_ratio.values)
    peak=np.maximum.accumulate(eq)
    dd=(eq/peak-1).min()
    print(year,"笔数",len(t),"终值倍数 %.2f"%(eq[-1]),"最大回撤 %.1f%%"%(dd*100),
          "胜率 %.1f%%"%(100*(t.profit_ratio>0).mean()),"每笔均值 %.3f%%"%(t.profit_ratio.mean()*100))
