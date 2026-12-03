import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/cross-exchange-kline/img"
import os; os.makedirs(OUT,exist_ok=True)
kl=pd.read_csv("/mnt/d/crypto-data/kl_compare.csv")
pn=pd.read_csv("/mnt/d/crypto-data/coin_pnl_both2.csv")
pn=pn.rename(columns={pn.columns[0]:"coin"})
pn["coin"]=pn["coin"].str.replace("/USDT:USDT","",regex=False)
d=kl.merge(pn,on="coin",how="left")
col={"best":"#2f7d32","mid":"#616161","worst":"#b3261e"}
# K1 scatter
fig,ax=plt.subplots(figsize=(7.2,6.4))
for g in ["best","mid","worst"]:
    s=d[d.group==g]
    ax.scatter(s.bn,s.ok,s=70,c=col[g],alpha=.85,edgecolor="white",linewidth=1,
               label={"best":"币安最好的一组","mid":"中间组","worst":"币安最差的一组"}[g])
lim=[-160,160]
ax.plot(lim,lim,"--",c="grey",lw=1)
ax.axhline(0,c="black",lw=.6); ax.axvline(0,c="black",lw=.6)
for _,r in d.iterrows():
    if abs(r.bn-r.ok)>60 or abs(r.bn)>60 or abs(r.ok)>60:
        ax.annotate(r.coin,(r.bn,r.ok),fontsize=9,xytext=(5,4),textcoords="offset points")
ax.set_xlabel("币安 2025 该币盈亏（USDT）"); ax.set_ylabel("OKX 2025 该币盈亏（USDT）")
ax.set_title("同一个币、两边 K 线几乎相同，盈亏却可以反号\n（散点=94 个两边都跑过的币，虚线为完全一致）",fontsize=11)
ax.legend(fontsize=9); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(f"{OUT}/k1_scatter.png",dpi=140); plt.close(fig)
# K2 metrics
s=d.sort_values("dclose_bp")
fig,axes=plt.subplots(1,3,figsize=(13.5,4.6))
axes[0].barh(s.coin,s.dclose_bp,color=[col[g] for g in s.group])
axes[0].set_title("收盘价平均绝对偏差（bp）"); axes[0].axvline(5,c="grey",ls="--",lw=1)
axes[0].set_xlabel("bp = 0.01%")
s2=d.sort_values("ret_corr")
axes[1].barh(s2.coin,s2.ret_corr,color=[col[g] for g in s2.group])
axes[1].set_xlim(0.9,1.001); axes[1].set_title("5 分钟收益相关系数"); axes[1].set_xlabel("corr")
s3=d.sort_values("rng_ratio")
axes[2].barh(s3.coin,s3.rng_ratio,color=[col[g] for g in s3.group])
axes[2].axvline(1,c="grey",ls="--",lw=1); axes[2].set_title("振幅比（币安/OKX）"); axes[2].set_xlabel("ratio")
for a in axes: a.grid(alpha=.25,axis="x"); a.tick_params(labelsize=9)
fig.suptitle("14 个抽样币的 K 线差异：偏差几个 bp、相关 0.99 上下、振幅比接近 1",fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/k2_metrics.png",dpi=140); plt.close(fig)
print("k1,k2 done")
