import pandas as pd, numpy as np, matplotlib, os
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/cross-exchange-kline/img"
d=pd.read_csv("/mnt/d/crypto-data/kl_final.csv")
col={"best":"#2f7d32","mid":"#616161","worst":"#b3261e"}
off={"ZEC":(-8,-18),"SPK":(-10,10),"WLFI":(8,6),"AIXBT":(-34,10),"MERL":(8,6),"XPL":(8,-2),
     "ACT":(-22,10),"MOODENG":(-62,-4),"ASTER":(8,-4),"ANIME":(6,8)}
fig,ax=plt.subplots(figsize=(7.8,6.6))
for g in ["best","mid","worst"]:
    s=d[d.group==g]
    ax.scatter(s.bn,s.ok,s=78,c=col[g],alpha=.9,edgecolor="white",linewidth=1.2,
               label={"best":"币安最好的一组（4）","mid":"中间组（6）","worst":"币安最差的一组（4）"}[g],zorder=3)
ax.plot([-170,170],[-170,170],"k--",lw=1,alpha=.6)
ax.axhline(0,c="black",lw=.6); ax.axvline(0,c="black",lw=.6)
for _,r in d.iterrows():
    dx,dy=off.get(r.coin,(6,6))
    ax.annotate(r.coin,(r.bn,r.ok),fontsize=9.5,xytext=(dx,dy),textcoords="offset points",zorder=4)
ax.set_xlim(-175,175); ax.set_ylim(-175,175)
ax.set_xlabel("币安 2025 该币盈亏（USDT）"); ax.set_ylabel("OKX 2025 该币盈亏（USDT）")
ax.set_title("同一个币、K 线几乎相同，两边盈亏却可以反号\n（94 个两边都跑过的币；虚线=两边完全一致）",fontsize=11.5)
ax.legend(fontsize=9,loc="lower right"); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(f"{OUT}/k1_scatter.png",dpi=140); plt.close(fig)
print("ok")
