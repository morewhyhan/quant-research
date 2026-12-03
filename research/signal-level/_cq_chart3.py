import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/coin-quality/img"
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01"); s["year"]=s.entry_time.dt.year
f=pd.read_feather("/mnt/d/crypto-data/coin_feat_age.ft")
d=s.merge(f[["coin","month","age_use","qv30"]],on=["coin","month"],how="inner")
d["qv_b"]=pd.cut(d.qv30,[0,3e6,1e7,3e7,1e8,3e8,1e12],labels=["<300万","300–1000万","1000–3000万","3000万–1亿","1–3亿",">3亿"])
d["age_b"]=pd.cut(d.age_use,[0,60,180,365,730,99999],labels=["<60天","60–180天","180–365天","1–2年",">2年"])
d["atr_b"]=pd.cut(d.atr_pct,[0,0.006,0.009,0.012,0.016,0.020,9],labels=["<0.6%","0.6–0.9%","0.9–1.2%","1.2–1.6%","1.6–2.0%",">2.0%"])
fig,axes=plt.subplots(1,3,figsize=(15,4.2))
for ax,(col,title) in zip(axes,[("qv_b","日均成交额（USDT）"),("age_b","上市天数"),("atr_b","入场时 5 分钟 ATR")]):
    t=d.groupby([col,"year"],observed=True).net.mean().unstack("year")*100
    x=np.arange(len(t)); w=0.38
    ax.bar(x-w/2,t[2025],w,label="2025",color="#c0392b")
    ax.bar(x+w/2,t[2026],w,label="2026",color="#2c3e50")
    ax.axhline(0,color="k",lw=.8); ax.set_xticks(x); ax.set_xticklabels(t.index,rotation=25,ha="right",fontsize=8)
    ax.set_title(title,fontsize=10); ax.set_ylabel("每笔净收益 %"); ax.grid(axis="y",alpha=.3)
axes[0].legend(frameon=False)
fig.suptitle("按币的属性分桶看每笔收益：没有一个分桶在两年同向（红=2025，深蓝=2026）",fontsize=11)
plt.tight_layout(); plt.savefig(OUT+"/q3_buckets.png",dpi=140); plt.close()
print("ok")
