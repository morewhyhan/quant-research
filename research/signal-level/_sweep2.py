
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
    return pd.DataFrame(ft(d))

RAT=[];MUL=[];chk=[]
for q in ["Q1","Q2","Q3","Q4"]:
    t=load(sorted(glob.glob(f"/mnt/d/crypto-data/bt_q_f20/{q}/*.zip"))[-1]).reset_index(drop=True)
    eqb=1000.0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    expo=t.stake_amount.values/eqb
    RAT.append(t.profit_ratio.values); MUL.append(expo/0.20)
    chk.append((q,np.prod(1+t.profit_ratio.values*expo)-1, t.profit_abs.sum()/1000))
ratio=np.concatenate(RAT); mult=np.concatenate(MUL)
for q,a,b in chk: print(f"{q} 复现 {a*100:+.2f}% vs 实际 {b*100:+.2f}%")

fs=np.round(np.arange(0.05,0.81,0.05),2); res=[]
for f in fs:
    eq=1000.0; peak=1000.0; mdd=0.0
    for i in range(len(ratio)):
        eq*=(1+ratio[i]*min(f*mult[i],0.60)); peak=max(peak,eq); mdd=max(mdd,1-eq/peak)
    res.append((f,eq/1000-1,mdd))
R=pd.DataFrame(res,columns=["f","ret","mdd"]); R.to_csv(OUT+"/sweep.csv",index=False)
print(R[R.f.isin([0.05,0.1,0.15,0.2,0.25,0.3,0.4,0.5])].to_string(index=False,float_format=lambda v:f"{v:.3f}"))

fig,ax=plt.subplots(1,2,figsize=(13.5,5.2))
ax[0].plot(R.f*100,R.ret*100,"o-",c="#d62728")
for _,r in R.iterrows():
    if abs(r.f-0.2)<1e-9 or abs(r.f-0.4)<1e-9:
        ax[0].annotate(f"{r.f*100:.0f}% → {r.ret*100:+.0f}%",(r.f*100,r.ret*100),textcoords="offset points",xytext=(8,8),fontsize=9)
ax[0].set_xlabel("单笔名义仓位 f (% 权益)"); ax[0].set_ylabel("2026 全年收益 %")
ax[0].set_title("同一份 1,056 笔信号：仓位越大，亏得越多"); ax[0].axhline(0,c="k",lw=.8); ax[0].grid(alpha=.3)
ax[1].plot(R.mdd*100,R.f*100,"o-",c="#1f77b4")
for _,r in R.iterrows():
    if abs(r.f-0.2)<1e-9 or abs(r.f-0.4)<1e-9:
        ax[1].annotate(f"{r.f*100:.0f}% 仓",(r.mdd*100,r.f*100),textcoords="offset points",xytext=(6,4),fontsize=9)
ax[1].set_xlabel("最大回撤 %"); ax[1].set_ylabel("单笔名义仓位 f (%)")
ax[1].set_title("仓位与回撤"); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(OUT+"/c6_sweep.png",dpi=140); plt.close(fig)

rng=np.random.default_rng(7); N=len(ratio); P=2000; rows=[]
for f in (0.10,0.15,0.20,0.25,0.30,0.40,0.50):
    r=ratio*np.minimum(f*mult,0.60)
    idx=rng.integers(0,N,size=(P,N))
    eq=np.concatenate([np.ones((P,1)),np.cumprod(1+r[idx],axis=1)],axis=1)
    peak=np.maximum.accumulate(eq,axis=1); dd=(1-eq/peak).max(axis=1)
    rows.append(dict(f=f,end_med=np.median(eq[:,-1]),p10=np.percentile(eq[:,-1],10),p90=np.percentile(eq[:,-1],90),
                     dd_med=np.median(dd),dd90=np.percentile(dd,90),p_halve=(eq[:,-1]<0.5).mean(),p_loss=(eq[:,-1]<1).mean()))
RS=pd.DataFrame(rows); RS.to_csv(OUT+"/risk.csv",index=False)
print(RS.to_string(index=False,float_format=lambda v:f"{v:.3f}"))

fig,ax=plt.subplots(1,2,figsize=(13.5,5.2))
ax[0].plot(RS.f*100,RS.end_med,"o-",c="#2ca02c",label="年末中位")
ax[0].fill_between(RS.f*100,RS.p10,RS.p90,alpha=.2,color="#2ca02c",label="10–90 分位")
ax[0].axhline(1,c="k",lw=.8,ls=":"); ax[0].set_xlabel("单笔名义仓位 f (%)"); ax[0].set_ylabel("年末权益 (1000 起，对数)")
ax[0].set_title("2,000 条重抽样：年末权益分布"); ax[0].legend(); ax[0].grid(alpha=.3)
ax[1].plot(RS.f*100,RS.dd_med*100,"o-",label="回撤中位")
ax[1].plot(RS.f*100,RS.dd90*100,"s--",label="回撤 90 分位")
ax[1].plot(RS.f*100,RS.p_halve*100,"^:",label="腰斩概率 %")
ax[1].set_xlabel("单笔名义仓位 f (%)"); ax[1].set_ylabel("%")
ax[1].set_title("同一批交易的 2,000 种排序"); ax[1].legend(); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(OUT+"/c7_risk.png",dpi=140); plt.close(fig)
