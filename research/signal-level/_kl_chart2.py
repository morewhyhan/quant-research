import pandas as pd, numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/cross-exchange-kline/img"
os.makedirs(OUT,exist_ok=True)
kl=pd.read_csv("/mnt/d/crypto-data/kl_compare.csv")
pn=pd.read_csv("/mnt/d/crypto-data/coin_pnl_both.csv")
pn["coin"]=pn.pair.str.replace("/USDT:USDT","",regex=False)
d=kl.merge(pn[["coin","bn","ok","bn_n","ok_n"]],on="coin",how="left")
col={"best":"#2f7d32","mid":"#616161","worst":"#b3261e"}
fig,ax=plt.subplots(figsize=(7.4,6.4))
for g in ["best","mid","worst"]:
    s=d[d.group==g]
    ax.scatter(s.bn,s.ok,s=70,c=col[g],alpha=.85,edgecolor="white",linewidth=1,
               label={"best":"币安最好的一组","mid":"中间组","worst":"币安最差的一组"}[g])
ax.plot([-160,160],[-160,160],"k--",lw=1)
ax.axhline(0,c="black",lw=.6); ax.axvline(0,c="black",lw=.6)
for _,r in d.iterrows():
    ax.annotate(r.coin,(r.bn,r.ok),fontsize=9,xytext=(5,4),textcoords="offset points")
ax.set_xlabel("币安 2025 该币盈亏（USDT）"); ax.set_ylabel("OKX 2025 该币盈亏（USDT）")
ax.set_title("同一个币、K 线几乎相同，两边盈亏却可以反号\n（94 个两边都跑过的币；虚线=完全一致）",fontsize=11)
ax.legend(fontsize=9); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(f"{OUT}/k1_scatter.png",dpi=140); plt.close(fig)
s=d.sort_values("dclose_bp")
fig,axes=plt.subplots(1,3,figsize=(13.8,4.8))
axes[0].barh(s.coin,s.dclose_bp,color=[col[g] for g in s.group])
axes[0].set_title("收盘价平均绝对偏差（bp）"); axes[0].axvline(5,c="grey",ls="--",lw=1); axes[0].set_xlabel("bp（0.01%）")
s2=d.sort_values("ret_corr"); axes[1].barh(s2.coin,s2.ret_corr,color=[col[g] for g in s2.group])
axes[1].set_xlim(0.9,1.002); axes[1].set_title("5 分钟收益相关系数")
s3=d.sort_values("rng_ratio"); axes[2].barh(s3.coin,s3.rng_ratio,color=[col[g] for g in s3.group])
axes[2].axvline(1,c="grey",ls="--",lw=1); axes[2].set_title("振幅比（币安 / OKX）")
for a in axes: a.grid(alpha=.25,axis="x"); a.tick_params(labelsize=9)
fig.suptitle("14 个抽样币：偏差几个 bp、相关 0.99 上下、振幅比≈1 —— K 线层面找不出差异",fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/k2_metrics.png",dpi=140); plt.close(fig)
d.to_csv("/mnt/d/crypto-data/kl_final.csv",index=False)
print(d[["coin","group","bn","ok","dclose_bp","dclose_p99_bp","ret_corr","rng_ratio","sd_o_bp","sd_b_bp","bn_n","ok_n"]].sort_values("gap" if "gap" in d else "bn").round(2).to_string())
