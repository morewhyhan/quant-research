import json,zipfile,io
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
Z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
with zipfile.ZipFile(Z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
start=eq.iloc[0]; fin=eq.iloc[-1]
eqm=eq.resample("1ME").last(); prev=eqm.shift(1).fillna(start)
pm=(eqm-prev).values; rm=((eqm/prev-1)*100).values
lab=[d.strftime("%y-%m") for d in eqm.index]; x=np.arange(len(eqm))
fig,(a1,a2)=plt.subplots(2,1,figsize=(13,8),gridspec_kw={"height_ratios":[1,1],"hspace":0.18})
for ax,v,yt,pct in [(a1,pm,"当月盈亏（USDT）",False),(a2,rm,"当月收益率 %",True)]:
    ax.bar(x,v,width=.62,color=["#27ae60" if k>0 else "#c0392b" for k in v])
    ax.axhline(0,color="k",lw=.8); ax.set_ylabel(yt); ax.grid(alpha=.25,axis="y")
    ax.set_xticks(x); ax.set_xticklabels(lab,fontsize=9)
    for xi,vi in zip(x,v):
        s=(f"{vi:+.0f}%" if pct else f"{vi:+.0f}")
        ax.annotate(s,(xi,vi),textcoords="offset points",xytext=(0,5 if vi>0 else -13),ha="center",fontsize=8)
    ax.margins(y=.16)
a1.set_title(f"2026 回测：每月赚/亏多少钱（USDT，上）与月度收益率（下）   合计 {fin-start:+.0f} USDT（{start:.0f} → {fin:.0f}）",fontsize=13)
plt.tight_layout(); plt.savefig("/mnt/d/crypto-data/v2_monthly.png",dpi=130,bbox_inches="tight")
print("ok")
