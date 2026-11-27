import sys,json,zipfile,io,os
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
z=sys.argv[1]; out=sys.argv[2]
with zipfile.ZipFile(z) as f:
    w=pd.read_feather(io.BytesIO(f.read([n for n in f.namelist() if "wallet" in n][0])))
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
tr=pd.DataFrame(st["trades"])
eq=w.assign(date=pd.to_datetime(w.date,utc=True)).set_index("date")["total_quote"].sort_index()
eq=eq[~eq.index.duplicated()]
peak=eq.cummax(); dd=(eq/peak-1)*100
start=eq.iloc[0]; fin=eq.iloc[-1]
fig,(a1,a2)=plt.subplots(2,1,figsize=(13,8.5),sharex=True,gridspec_kw={"height_ratios":[3,1],"hspace":0.08})
a1.plot(eq.index,eq.values,color="#c0392b",lw=1.6,label=f"策略权益（起点 {start:.2f} USDT）")
btcf="/tmp/btc_okx_daily.feather"
if os.path.exists(btcf):
    btc=pd.read_feather(btcf)
    s=btc["close"].copy(); s.index=pd.to_datetime(s.index,utc=True); s=s.sort_index()
    s=s[(s.index>=eq.index[0])&(s.index<=eq.index[-1]+pd.Timedelta(days=2))]
    if len(s)>2:
        a1.plot(s.index,s.values/s.iloc[0]*start,color="#7f8c8d",lw=1.0,ls="--",label="BTC 同起点归一（参考）")
a1.set_yscale("log"); a1.set_ylabel("权益（对数轴，USDT）")
a1.grid(alpha=.25,which="both",lw=.5); a1.legend(loc="upper left",fontsize=9)
a1.set_title(f"2026 回测 {eq.index[0].date()} ~ {eq.index[-1].date()}   收益 {(fin/start-1)*100:+.0f}%  最大回撤 {dd.min():.1f}%  {len(tr)} 笔",fontsize=13)
a2.fill_between(dd.index,dd.values,0,color="#2c3e50",alpha=.55)
a2.set_ylabel("回撤 %"); a2.set_xlabel("日期"); a2.grid(alpha=.25,lw=.5); a2.set_ylim(min(dd.min()*1.15,-5),1)
a2.axhline(0,color="k",lw=.6)
plt.tight_layout(); plt.savefig(out,dpi=130,bbox_inches="tight")
print(f"start {start:.2f} end {fin:.2f} ret {(fin/start-1)*100:+.2f}% dd {dd.min():.2f}% trades {len(tr)}")
print("saved",out)