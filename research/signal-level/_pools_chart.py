
import zipfile,json,glob
import numpy as np,pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/d/crypto-data/frac2026"; QS=["Q1","Q2","Q3","Q4"]
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d)); t["close_date"]=pd.to_datetime(t["close_date"],utc=True,format="mixed")
    return t
def series(root,w0):
    R=[];M=[];D=[]
    for q in QS:
        zs=sorted(glob.glob(f"{root}/{q}/*.zip"))
        if not zs: continue
        t=load(zs[-1]).sort_values("close_date").reset_index(drop=True)
        eqb=w0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
        R.append(t.profit_ratio.values); M.append((t.stake_amount.values/eqb)/0.20); D.append(t.close_date.values)
    return np.concatenate(R),np.concatenate(M),np.concatenate(D)
def path(R,M,f,cap=0.60,w0=1000.0):
    eq=w0; out=[]
    for i in range(len(R)):
        eq*=(1+R[i]*min(f*M[i],cap)); out.append(eq)
    return np.array(out)
sets={"clean(2025前200)":series("/mnt/d/crypto-data/bt_q_f20",1000.0),
      "live(现役200)":series("/mnt/d/crypto-data/bt_livepool_q",288.74)}
for k,(R,M,D) in sets.items():
    print(k,"n",len(R),"per %.3f%%"%(R.mean()*100),"mult med %.2f max %.2f"%(np.median(M),M.max()))
    for f in (0.2,0.4):
        p=path(R,M,f); dd=(1-p/np.maximum.accumulate(p)).max()
        print("   f=%.1f final %.0f (%+.0f%%) DD %.1f%%"%(f,p[-1],p[-1]/10-100,dd*100))
fig,ax=plt.subplots(2,1,figsize=(13,8.5),height_ratios=[2,1],sharex=True)
sty={("clean(2025前200)",0.2):"#1f77b4",("clean(2025前200)",0.4):"#aec7e8",("live(现役200)",0.2):"#d62728",("live(现役200)",0.4):"#ff9896"}
for (name,f),c in sty.items():
    R,M,D=sets[name]; p=path(R,M,f); dd=1-p/np.maximum.accumulate(p)
    ax[0].plot(D,p,color=c,lw=1.4,label=f'{name} / {f*100:.0f}% 仓 → {p[-1]:.0f} ({p[-1]/10-100:+.0f}%)')
    ax[1].fill_between(D,-dd*100,0,color=c,alpha=.3,label=f'{name} {f*100:.0f}% 回撤 {dd.max()*100:.0f}%')
ax[0].set_yscale("log"); ax[0].axhline(1000,ls=":",c="gray"); ax[0].legend(fontsize=9); ax[0].set_ylabel("权益 (USDT, 对数)")
ax[0].set_title("2026 全年：两种币池 × 两种仓位（归一化到 1000 起，无地板）")
ax[1].set_ylabel("回撤 %"); ax[1].legend(fontsize=8); ax[1].set_xlabel("日期")
fig.tight_layout(); fig.savefig(OUT+"/c8_pools.png",dpi=140); plt.close(fig)
