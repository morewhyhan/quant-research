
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
eqbefore=1000.0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
mult=t.stake_amount.values/(eqbefore*0.20)
raw=t.profit_ratio.values/(t.stake_amount.values/eqbefore)
rng=np.random.default_rng(7)
N=len(t); P=2000
rows=[]
for f in (0.10,0.15,0.20,0.25,0.30,0.40,0.50):
    s=np.minimum(f*mult,0.60)
    r=raw*s
    idx=rng.integers(0,N,size=(P,N))
    paths=np.cumprod(1+r[idx],axis=1)
    eq=np.concatenate([np.ones((P,1)),paths],axis=1)
    peak=np.maximum.accumulate(eq,axis=1)
    dd=(1-eq/peak).max(axis=1)
    rows.append(dict(f=f,end_med=np.median(eq[:,-1]),end_p10=np.percentile(eq[:,-1],10),
                     end_p90=np.percentile(eq[:,-1],90),dd_med=np.median(dd),dd_p90=np.percentile(dd,90),
                     p_halve=(eq[:,-1]<0.5).mean(),p_loss=(eq[:,-1]<1.0).mean(),
                     p_dd50=(dd>0.5).mean()))
R=pd.DataFrame(rows)
R.to_csv(OUT+"/risk.csv",index=False)
print(R.to_string(index=False,float_format=lambda v:f"{v:.4f}"))

fig,ax=plt.subplots(1,2,figsize=(13.5,5.2))
ax[0].plot(R.f*100,R.end_med,"o-",label="年末中位")
ax[0].fill_between(R.f*100,R.end_p10,R.end_p90,alpha=.2,label="10–90 分位")
ax[0].set_yscale("log"); ax[0].set_xlabel("单笔名义仓位 f (%)"); ax[0].set_ylabel("年末权益 (1000 起, 对数)")
ax[0].set_title("2,000 条重抽样路径：收益的分布"); ax[0].legend()
ax[1].plot(R.f*100,R.dd_med*100,"o-",label="回撤中位")
ax[1].plot(R.f*100,R.dd_p90*100,"s--",label="回撤 90 分位")
ax[1].plot(R.f*100,R.p_halve*100,"^:",label="腰斩概率 %")
ax[1].set_xlabel("单笔名义仓位 f (%)"); ax[1].set_ylabel("%")
ax[1].set_title("同一批交易的 2,000 种排序：风险随仓位"); ax[1].legend()
fig.tight_layout(); fig.savefig(OUT+"/c7_risk.png",dpi=140); plt.close(fig)
