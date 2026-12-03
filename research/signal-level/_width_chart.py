import glob, os, zipfile, json, pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/coin-quality/img"
base="/mnt/d/crypto-data/bt_width"
def load(v):
    frames=[]
    for d in sorted(glob.glob(os.path.join(base,v+"_M*"))):
        zs=sorted(glob.glob(os.path.join(d,"backtest-result-*.zip")),key=os.path.getmtime)
        if not zs: continue
        z=zipfile.ZipFile(zs[-1]); name=[n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
        j=json.loads(z.read(name)); st=j["strategy"][list(j["strategy"])[0]]
        frames.append(pd.DataFrame(st["trades"]))
    t=pd.concat(frames,ignore_index=True)
    t["close_date"]=pd.to_datetime(t.close_date,utc=True)
    return t.sort_values("close_date")
res={}
for v in ["w100","w150"]:
    p=os.path.join(base,v+"_M12")
    if not os.path.isdir(p): print("skip",v); continue
    t=load(v)
    eq=1000+t.profit_abs.cumsum(); dd=(eq/eq.cummax()-1).min()
    res[v]=dict(n=len(t),final=float(eq.iloc[-1]),dd=float(dd),ev=float(t.profit_ratio.mean()*100))
print(res)
json.dump(res,open(base+"/summary.json","w"),indent=1)
if res:
    base_row={"n":926,"final":2140.0,"dd":-0.147,"ev":0.45}
    rows=[("前 200（基准）",base_row)]+[(k.upper().replace("W","前 "),res[k]) for k in ["w150","w100"] if k in res]
    fig,axes=plt.subplots(1,3,figsize=(12,3.8))
    for ax,(key,title) in zip(axes,[("final","期末权益（1,000 起）"),("dd","最大回撤 %"),("ev","每笔均值 %")]):
        vals=[r[1][key]*(100 if key=="dd" else 1) for r in rows]
        cols=["#7f8c8d" if i==0 else "#c0392b" for i in range(len(rows))]
        ax.bar([r[0] for r in rows],vals,color=cols)
        ax.set_title(title,fontsize=10); ax.grid(axis="y",alpha=.3)
        for i,v in enumerate(vals):
            ax.annotate(("%.0f"%v) if key=="final" else ("%+.1f"%v),(i,v),ha="center",va="bottom",fontsize=9)
    fig.suptitle("2025 全年：把 OKX 名单从 200 收窄（同一策略、同一份数据、固定 200 USDT）",fontsize=11)
    plt.tight_layout(); plt.savefig(OUT+"/q4_width.png",dpi=140); plt.close()
    print("chart ok")
