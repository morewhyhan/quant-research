import json,zipfile,io,sys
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
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"]); tr["close_ts"]=pd.to_datetime(tr.close_date,utc=True); tr=tr.sort_values("close_ts")
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
start=eq.iloc[0]; fin=eq.iloc[-1]
peak=eq.cummax(); dd=(eq/peak-1)*100
i_min=eq.idxmin()

# V1 线性权益
fig,(a1,a2)=plt.subplots(2,1,figsize=(13,8),sharex=True,gridspec_kw={"height_ratios":[3,1],"hspace":0.08})
a1.plot(eq.index,eq.values,color="#c0392b",lw=1.3)
a1.fill_between(eq.index,eq.values,start,color="#c0392b",alpha=.12)
a1.axhline(start,color="#555",lw=.8,ls=":")
a1.set_ylabel("账户权益（USDT，线性）")
a1.set_title(f"2026 回测：账户权益（线性坐标）  起点 {start:.0f} → 末值 {fin:.0f}  最大回撤 {dd.min():.1f}%",fontsize=13)
for t,txt,dy,ha in [(eq.index[0],f"{start:.0f}",10,"left"),(i_min,f"最低 {eq.min():.0f}\n{i_min.date()}",-38,"center"),(eq.idxmax(),f"最高 {eq.max():.0f}",10,"center"),(eq.index[-1],f"{fin:.0f}",10,"right")]:
    y=eq[t]; a1.annotate(txt,(t,y),textcoords="offset points",xytext=(0,dy),ha=ha,fontsize=9,color="#111")
a1.set_ylim(0,eq.max()*1.12); a1.grid(alpha=.25)
a2.fill_between(dd.index,dd.values,0,color="#2c3e50",alpha=.6); a2.set_ylabel("回撤 %"); a2.grid(alpha=.25)
a2.axhline(0,color="k",lw=.6); a2.set_ylim(dd.min()*1.15,1)
plt.tight_layout(); plt.savefig(f"{OUT}/v1_linear.png",dpi=130,bbox_inches="tight"); plt.close()

# V2 月度盈亏(USDT) + 月度收益率
eqm=eq.resample("1ME").last(); prev=eqm.shift(1).fillna(start)
pm=eqm-prev; rm=(eqm/prev-1)*100
fig,(a1,a2)=plt.subplots(2,1,figsize=(13,8),sharex=True,gridspec_kw={"height_ratios":[1,1],"hspace":0.12})
c1=["#27ae60" if v>0 else "#c0392b" for v in pm]
a1.bar(eqm.index,pm.values,width=20,color=c1)
for x,v in zip(eqm.index,pm.values):
    a1.annotate(f"{v:+.0f}",(x,v),textcoords="offset points",xytext=(0,4 if v>0 else -12),ha="center",fontsize=8)
a1.axhline(0,color="k",lw=.8); a1.set_ylabel("当月盈亏（USDT）"); a1.grid(alpha=.25,axis="y")
a1.set_title(f"2026 回测：每月赚/亏多少钱（USDT）与月度收益率   合计 {fin-start:+.0f} USDT",fontsize=13)
c2=["#27ae60" if v>0 else "#c0392b" for v in rm]
a2.bar(eqm.index,rm.values,width=20,color=c2)
for x,v in zip(eqm.index,rm.values):
    a2.annotate(f"{v:+.0f}%",(x,v),textcoords="offset points",xytext=(0,4 if v>0 else -12),ha="center",fontsize=8)
a2.axhline(0,color="k",lw=.8); a2.set_ylabel("当月收益率 %"); a2.grid(alpha=.25,axis="y")
plt.tight_layout(); plt.savefig(f"{OUT}/v2_monthly.png",dpi=130,bbox_inches="tight"); plt.close()

# V3 逐笔累计盈亏
tr["cum"]=tr.profit_abs.cumsum()
x=np.arange(1,len(tr)+1)
fig,a1=plt.subplots(figsize=(13,7))
a1.plot(x,tr["cum"].values,color="#2980b9",lw=1.4,label="累计盈亏（USDT）")
a1.fill_between(x,tr["cum"].values,0,color="#2980b9",alpha=.10)
a1.plot(x,tr.profit_abs.rolling(100,min_periods=20).sum().values,color="#e67e22",lw=1.2,ls="--",label="最近 100 笔合计（滚动）")
a1.axhline(0,color="k",lw=.8)
a1.set_xlabel("第几笔交易"); a1.set_ylabel("USDT")
a1.set_title(f"2026 回测：按“交易笔数”看的累计盈亏   {len(tr)} 笔   终值 {tr['cum'].iloc[-1]:+.0f} USDT",fontsize=13)
a1.legend(loc="upper left"); a1.grid(alpha=.25)
plt.tight_layout(); plt.savefig(f"{OUT}/v3_pertrade.png",dpi=130,bbox_inches="tight"); plt.close()

# V4 对数 + 阶段标注
fig,a1=plt.subplots(figsize=(13,7.5))
a1.plot(eq.index,eq.values,color="#c0392b",lw=1.5)
a1.set_yscale("log"); a1.grid(alpha=.25,which="both",lw=.5)
a1.set_ylabel("账户权益（USDT，对数轴）")
a1.set_title(f"2026 回测：对数坐标下的权益变化   {start:.0f} → {fin:.0f}（{(fin/start):.1f} 倍）",fontsize=13)
marks=[(eq.index[0],start,"起点"),(eq.loc[:'2026-03-01'].idxmax(),eq.loc[:'2026-03-01'].max(),"3月高点"),
       (eq.loc[:'2026-07-10'].idxmin(),eq.loc[:'2026-07-10'].min(),"7月谷底"),(eq.idxmax(),eq.max(),"最高"),(eq.index[-1],fin,"当前")]
for t,y,lab in marks:
    a1.annotate(f"{lab}\n{y:.0f}",(t,y),textcoords="offset points",xytext=(0,12),ha="center",fontsize=9)
plt.tight_layout(); plt.savefig(f"{OUT}/v4_log.png",dpi=130,bbox_inches="tight"); plt.close()
print("done", fin, start, len(tr))
