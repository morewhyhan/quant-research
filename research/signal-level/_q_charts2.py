import json,zipfile,io
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
OUT="/mnt/d/crypto-data"
with zipfile.ZipFile(Z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
start=eq.iloc[0]; fin=eq.iloc[-1]

# V2 categorical months
eqm=eq.resample("1ME").last(); prev=eqm.shift(1).fillna(start)
pm=(eqm-prev).values; rm=((eqm/prev-1)*100).values
lab=[d.strftime("%y-%m") for d in eqm.index]
x=np.arange(len(eqm))
fig,(a1,a2)=plt.subplots(2,1,figsize=(13,8),gridspec_kw={"height_ratios":[1,1],"hspace":0.18})
for ax,v,yty in [(a1,pm,"当月盈亏（USDT）"),(a2,rm,"当月收益率 %")]:
    ax.bar(x,v,width=.62,color=["#27ae60" if k>0 else "#c0392b" for k in v])
    ax.axhline(0,color="k",lw=.8); ax.set_ylabel(yty); ax.grid(alpha=.25,axis="y")
    ax.set_xticks(x); ax.set_xticklabels(lab,fontsize=9)
    for xi,vi in zip(x,v):
        ax.annotate(f"{vi:+.0f}" if yty.endswith("USDT") else f"{vi:+.0f}%",(xi,vi),textcoords="offset points",
                    xytext=(0,5 if vi>0 else -13),ha="center",fontsize=8)
    ax.margins(y=.16)
a1.set_title(f"2026 回测：每月赚/亏多少钱（USDT）与月度收益率   合计 {fin-start:+.0f} USDT（{start:.0f} → {fin:.0f}）",fontsize=13)
plt.tight_layout(); plt.savefig(f"{OUT}/v2_monthly.png",dpi=130,bbox_inches="tight"); plt.close()

# V4 log with fixed labels
peak=eq.cummax(); dd=(eq/peak-1)*100
fig,a1=plt.subplots(figsize=(13,7.5))
a1.plot(eq.index,eq.values,color="#c0392b",lw=1.5)
a1.set_yscale("log"); a1.grid(alpha=.25,which="both",lw=.5)
a1.set_ylabel("账户权益（USDT，对数轴）")
a1.set_title(f"2026 回测：对数坐标下的权益变化   {start:.0f} → {fin:.0f}（{fin/start:.1f} 倍）   最大回撤 {dd.min():.1f}%",fontsize=13)
pts=[(eq.index[0],start,"起点",(12,10),"left"),(eq.loc[:"2026-03-05"].idxmax(),eq.loc[:"2026-03-05"].max(),"3 月高点",(0,14),"center"),
     (eq.loc[:"2026-07-10"].idxmin(),eq.loc[:"2026-07-10"].min(),"7 月谷底",(0,-26),"center"),
     (eq.idxmax(),eq.max(),"最高",(-14,10),"right"),(eq.index[-1],fin,"11-26 当前",(-6,-20),"right")]
for t,y,lab_,off,ha in pts:
    a1.annotate(f"{lab_}\n{y:.0f}",(t,y),textcoords="offset points",xytext=off,ha=ha,fontsize=9)
a1.margins(y=.12,x=.02)
plt.tight_layout(); plt.savefig(f"{OUT}/v4_log.png",dpi=130,bbox_inches="tight"); plt.close()
print("ok")
