import glob, json, os, zipfile, pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/cross-exchange-kline/img"
def load(base):
    rows=[]
    for seg in sorted(os.listdir(base)):
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        rows.append(pd.DataFrame(list(d["strategy"].values())[0]["trades"]))
    t=pd.concat(rows,ignore_index=True)
    for c in ("open_date","close_date"): t[c]=pd.to_datetime(t[c],utc=True)
    t["pnl"]=t.stake_amount*t.profit_ratio
    return t.sort_values(["close_date","open_date"])
b=load("/mnt/d/crypto-data/bt_b200")
k=load("/mnt/d/crypto-data/bt_okxpool_bin")
o=load("/mnt/d/crypto-data/bt_fx200"); o=o[o.open_date.dt.year==2025].sort_values(["close_date","open_date"])
def curve(t,start=1000.0):
    return t.close_date.values, start+t.pnl.cumsum().values
res={}
fig,axes=plt.subplots(2,1,figsize=(12.4,8.4),gridspec_kw={"height_ratios":[2.1,1]})
ax=axes[0]
for nm,t,c in [("币安数据 + 币安前200池",b,"#1565c0"),("币安数据 + OKX前200池",k,"#2f7d32"),("OKX数据 + OKX前200池",o,"#b3261e")]:
    x,y=curve(t); ax.plot(x,y,lw=1.4,label=f"{nm}  →  {y[-1]:,.0f}",c=c)
    eq=y; pk=np.maximum.accumulate(eq); res[nm]={"final":float(eq[-1]),"ret":float(eq[-1]/1000-1),"mdd":float((eq-pk).min()/pk.max()),
        "n":int(len(t)),"mean_pr":float(t.profit_ratio.mean()),"win":float((t.profit_ratio>0).mean())}
ax.axhline(1000,c="grey",ls="--",lw=1); ax.set_ylabel("账户权益（USDT）")
ax.set_title("同一策略、同一份 5 分钟数据，只把「200 个币的名单」换掉：结果从 +55% 变成 +119%",fontsize=12)
ax.legend(fontsize=9.5,loc="upper left"); ax.grid(alpha=.25)
ax2=axes[1]
mb=b.set_index("close_date").pnl.resample("ME").sum(); mk=k.set_index("close_date").pnl.resample("ME").sum(); mo=o.set_index("close_date").pnl.resample("ME").sum()
x=np.arange(12); w=.27
ax2.bar(x-w,mb.values,w,color="#1565c0",label="币安池")
ax2.bar(x,mk.reindex(mb.index).fillna(0).values,w,color="#2f7d32",label="OKX池(币安数据)")
ax2.bar(x+w,mo.reindex(mb.index).fillna(0).values,w,color="#b3261e",label="OKX池(OKX数据)")
ax2.set_xticks(x); ax2.set_xticklabels([f"25-{i+1:02d}" for i in range(12)],fontsize=9)
ax2.set_ylabel("当月盈亏（USDT）"); ax2.legend(fontsize=9); ax2.grid(alpha=.25,axis="y")
ax2.axhline(0,c="black",lw=.8)
fig.tight_layout(); fig.savefig(f"{OUT}/k5_counterfactual.png",dpi=140); plt.close(fig)
json.dump(res,open("/mnt/d/crypto-data/kl_counterfactual.json","w"),ensure_ascii=False,indent=1)
for kk,v in res.items(): print(kk, {a:(round(b,4) if isinstance(b,float) else b) for a,b in v.items()})
