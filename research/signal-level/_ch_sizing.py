import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
bs=pd.read_csv("/tmp/bs_fx.csv")
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values; mu=t.mult.values; ts=pd.to_datetime(t.close_timestamp,unit="ms")
fig,ax=plt.subplots(1,2,figsize=(14,5.2))
f=bs.f*100
ax[0].plot(f,bs.med,marker="o",color="#c0392b",label="终值中位")
ax[0].plot(f,bs.p10,marker="s",ls="--",color="#e67e22",label="10 分位（差路径）")
ax[0].set_yscale("log"); ax[0].set_xlabel("单笔名义仓位（占权益 %）"); ax[0].set_ylabel("两年后权益（1000 起，对数）")
ax[0].axvline(12,color="#2980b9",ls=":",lw=1.5); ax[0].legend(); ax[0].grid(alpha=.3)
ax[0].set_title("仓位越大，中位收益越高（但 10 分位几乎不动）")
ax2=ax[1]
ax2.bar(f-1.2,bs.dd20*100,width=2.2,color="#f5b7b1",label="回撤 >20% 的概率")
ax2.bar(f+1.2,bs.dd30*100,width=2.2,color="#e74c3c",label="回撤 >30% 的概率")
ax2.set_ylabel("概率 %"); ax2.set_xlabel("单笔名义仓位（占权益 %）")
ax3=ax2.twinx(); ax3.plot(f,bs.ddmed*100,color="#2c3e50",marker="o",lw=2,label="回撤中位")
ax3.set_ylabel("回撤中位 %",color="#2c3e50")
ax2.axvline(12,color="#2980b9",ls=":",lw=1.5)
h1,l1=ax2.get_legend_handles_labels(); h2,l2=ax3.get_legend_handles_labels()
ax2.legend(h1+h2,l1+l2,loc="upper left",fontsize=9)
ax2.set_title("代价：仓位越大，深回撤概率直线上升")
ax2.grid(alpha=.25)
plt.tight_layout(); plt.savefig("/mnt/d/crypto-data/frac2026/c9_sizing.png",dpi=140)
fig,ax=plt.subplots(figsize=(13,5.5))
for f_,c in [(0.08,"#95a5a6"),(0.10,"#3498db"),(0.12,"#c0392b"),(0.15,"#e67e22"),(0.20,"#8e44ad")]:
    eq=1000*np.cumprod(1+np.minimum(f_*mu,0.99)*pr)
    ax.plot(ts,eq,lw=1.2,color=c,label=f"f={f_*100:.0f}%  终值 {eq[-1]:.0f}")
    peak=np.maximum.accumulate(eq); dd=eq/peak-1
    ax.fill_between(ts,1000,eq,color=c,alpha=0.04)
ax.set_yscale("log"); ax.set_ylabel("权益（USDT，对数）")
ax.axvline(pd.Timestamp("2026-01-01"),color="k",ls="--",lw=1)
ax.text(pd.Timestamp("2026-01-03"),ax.get_ylim()[1]*0.85,"← 2025｜2026 →",fontsize=9)
ax.set_title("同一批交易、不同仓位：2025-01 至 2026-11 权益曲线（1000 起，每月重排币池）")
ax.legend(loc="upper left",fontsize=9); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("/mnt/d/crypto-data/frac2026/c10_curves.png",dpi=140)
print("saved")