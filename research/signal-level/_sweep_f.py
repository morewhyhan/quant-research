
import zipfile,json,glob
import numpy as np,pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/d/crypto-data/frac2026"

def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d)); t["close_date"]=pd.to_datetime(t["close_date"],utc=True,format="mixed")
    return t.sort_values("close_date").reset_index(drop=True)

t=load(sorted(glob.glob("/mnt/d/crypto-data/bt_f20_2026/*.zip"))[-1])
eq0=1000.0
eqbefore=eq0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
mult=t.stake_amount.values/(eqbefore*0.20)          # 波动×区间 合并倍数（含封顶效应）
raw=t.profit_ratio.values/(t.stake_amount.values/eqbefore)  # 每单位敞口的原始收益率

fs=np.round(np.arange(0.05,0.81,0.05),2)
res=[]
for f in fs:
    eq=eq0; peak=eq0; mdd=0.0; path=[]
    for i in range(len(t)):
        s=min(f*mult[i],0.60)
        r=raw[i]*s
        eq*= (1+r); path.append(eq)
        peak=max(peak,eq); mdd=max(mdd,1-eq/peak)
    path=np.array(path)
    rets=np.array(path[1:]/path[:-1]-1) if False else None
    lg=np.log(path[-1]/eq0)/len(path)
    res.append((f,path[-1]/eq0-1,mdd,np.exp(lg)-1,path))
R=pd.DataFrame([(a,b,c,d) for a,b,c,d,_ in res],columns=["f","ret","mdd","g"])
print(R.to_string(index=False,float_format=lambda v:f"{v:.4f}"))
R.to_csv(OUT+"/sweep.csv",index=False)
np.save(OUT+"/paths.npy",np.array([p for *_,p in res]))

fig,ax=plt.subplots(1,2,figsize=(13.5,5.2))
ax[0].plot(R.f*100,R.ret*100,"o-",c="#d62728")
for _,r in R.iterrows():
    if r.f in (0.2,0.4): ax[0].annotate(f"{r.f*100:.0f}%  {r.ret*100:.0f}%",(r.f*100,r.ret*100),textcoords="offset points",xytext=(6,6),fontsize=9)
ax[0].set_xlabel("单笔名义仓位 f (% 权益)"); ax[0].set_ylabel("2026 全年收益 %")
ax[0].set_title("仓位越大，收益越陡（同一份信号）"); ax[0].axhline(0,c="k",lw=.8)
ax[1].plot(R.mdd*100,R.ret*100,"o-",c="#1f77b4")
for _,r in R.iterrows():
    if r.f in (0.2,0.4): ax[1].annotate(f"{r.f*100:.0f}% →DD {r.mdd*100:.0f}%",(r.mdd*100,r.ret*100),textcoords="offset points",xytext=(6,-12),fontsize=9)
ax[1].set_xlabel("最大回撤 %"); ax[1].set_ylabel("全年收益 %")
ax[1].set_title("收益与回撤同步放大：这就是取舍本身")
fig.tight_layout(); fig.savefig(OUT+"/c6_sweep.png",dpi=140); plt.close(fig)

# 每笔权益相对收益的分布，用于说明「同样的交易、不同的放大倍数」
per=raw*0.20*mult
print("raw mean %.4f sd %.4f  f20 per-trade mean %.4f sd %.4f"%(raw.mean(),raw.std(),per.mean(),per.std()))
