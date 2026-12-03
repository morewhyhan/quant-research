import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/coin-quality/img"
import os; os.makedirs(OUT,exist_ok=True)

F=["qv30","qv_sd","vol30","ret30","dd30","rng30","amp30","spike30","age_days","beta_btc"]
ic25={"qv30":-0.068,"qv_sd":0.001,"vol30":0.010,"ret30":0.001,"dd30":-0.022,"rng30":0.017,"amp30":0.009,"spike30":0.037,"age_days":0.037,"beta_btc":-0.017}
ic26={"qv30":-0.065,"qv_sd":0.074,"vol30":0.037,"ret30":-0.050,"dd30":-0.019,"rng30":0.089,"amp30":0.019,"spike30":0.004,"age_days":-0.114,"beta_btc":-0.100}
lab={"qv30":"30日成交额","qv_sd":"成交额波动","vol30":"30日波动率","ret30":"30日涨跌","dd30":"30日回撤","rng30":"30日振幅","amp30":"单根振幅","spike30":"暴涨日占比","age_days":"上市天数","beta_btc":"与BTC相关"}
fig,ax=plt.subplots(figsize=(10,4.2))
x=np.arange(len(F)); w=0.38
ax.bar(x-w/2,[ic25[f] for f in F],w,label="2025（10 个月）",color="#c0392b")
ax.bar(x+w/2,[ic26[f] for f in F],w,label="2026（6 个月）",color="#2c3e50")
ax.axhline(0,color="k",lw=.8)
ax.set_xticks(x); ax.set_xticklabels([lab[f] for f in F],rotation=20,ha="right")
ax.set_ylabel("横截面 Spearman IC")
ax.set_title("10 个事前特征、每个月算一次排名相关性：没有一个是两年同号且显著")
ax.legend(frameon=False); ax.grid(axis="y",alpha=.3)
for i,f in enumerate(F):
    if np.sign(ic25[f])!=np.sign(ic26[f]):
        ax.annotate("符号翻转",(i,max(ic25[f],ic26[f])+0.012),ha="center",fontsize=8,color="#e67e22")
plt.tight_layout(); plt.savefig(OUT+"/q1_ic.png",dpi=140); plt.close()

# q2: observed vs noise vs true + scatter 25 vs 26
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False); s["year"]=s.entry_time.dt.year
fig,axes=plt.subplots(1,2,figsize=(12,4.4))
g25=s[s.year==2025].groupby("coin").agg(n=("net","size"),ev=("net","mean"),sd=("net","std")); g25=g25[g25.n>=20]
g26=s[s.year==2026].groupby("coin").agg(n=("net","size"),ev=("net","mean"),sd=("net","std")); g26=g26[g26.n>=20]
lab_,obs,noi=[],[],[]
for nm,g in [("2025",g25),("2026",g26)]:
    o=np.sqrt(g.ev.var())*100; nz=np.sqrt((g.sd**2/g.n).mean())*100
    lab_.append(nm); obs.append(o); noi.append(nz)
x=np.arange(2); w=0.26
axes[0].bar(x-w,[o-n for o,n in zip(obs,noi)],w,label="真实差异（估）",color="#8e9eb0")
axes[0].bar(x,[n for n in noi],w,label="纯噪声",color="#d5dbe2")
axes[0].bar(x+w,[o for o in obs],w,label="看到的差异",color="#c0392b")
axes[0].set_xticks(x); axes[0].set_xticklabels(lab_); axes[0].set_ylabel("币与币之间 EV 的标准差 (%)")
axes[0].set_title("单币年均值：看到的一半是运气"); axes[0].legend(frameon=False,fontsize=8); axes[0].grid(axis="y",alpha=.3)
j=g25.join(g26,lsuffix="_25",rsuffix="_26",how="inner"); j=j[(j.n_25>=10)&(j.n_26>=10)]
axes[1].scatter(j.ev_25*100,j.ev_26*100,s=22,alpha=.7,color="#2980b9")
axes[1].axhline(0,color="k",lw=.6); axes[1].axvline(0,color="k",lw=.6)
from scipy.stats import pearsonr
r=pearsonr(j.ev_25,j.ev_26)[0]
axes[1].set_xlabel("2025 该币每笔均值 (%)"); axes[1].set_ylabel("2026 该币每笔均值 (%)")
axes[1].set_title("2025 vs 2026：%d 个币，相关 %.2f —— 去年好的今年不一定好"%(len(j),r))
axes[1].grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT+"/q2_dispersion.png",dpi=140); plt.close()
print("ok",obs,noi,r)
