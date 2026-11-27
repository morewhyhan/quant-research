import glob, json, os, zipfile, pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
plt.rcParams["figure.dpi"]=130

base="/mnt/d/crypto-data/bt_fx200"
rows=[]
for seg in sorted(os.listdir(base)):
    z=sorted(glob.glob(os.path.join(base,seg,"*.zip")))[-1]
    with zipfile.ZipFile(z) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    st=list(d["strategy"].values())[0]
    rows.append(pd.DataFrame(st["trades"]))
t=pd.concat(rows,ignore_index=True)
t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
t=t.sort_values("close_date").reset_index(drop=True)
eq=1000+t.profit_abs.cumsum()
peak=eq.cummax(); ddp=eq/peak-1
out="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/fixed-stake-20/img"
os.makedirs(out,exist_ok=True)

# c1 equity + drawdown
fig,(a1,a2)=plt.subplots(2,1,figsize=(11,6.6),sharex=True,gridspec_kw={"height_ratios":[3,1]})
a1.plot(t.close_date,eq,color="#c0392b",lw=1.2)
a1.set_yscale("log")
a1.axhline(1000,color="gray",ls=":",lw=0.9)
a1.set_title("固定 200 USDT + 每月滚动币池：2025-01 至 2026-11 权益曲线（对数轴） 1000 → %.0f（%+.1f%%）"%(eq.iloc[-1],(eq.iloc[-1]/1000-1)*100),fontsize=11)
a1.set_ylabel("账户权益 (USDT)")
for d,lab in [((t.close_date.iloc[0]),"起点 1000")]: pass
a1.annotate("起点 1000",(t.close_date.iloc[0],1000),textcoords="offset points",xytext=(6,10),fontsize=9,color="#555")
imax=eq.idxmax(); imin=eq.idxmin()
a1.annotate("最高 %.0f"%eq.max(),(t.close_date[imax],eq.max()),textcoords="offset points",xytext=(-18,16),fontsize=9,color="#c0392b")
a1.annotate("期末 %.0f"%eq.iloc[-1],(t.close_date.iloc[-1],eq.iloc[-1]),textcoords="offset points",xytext=(10,-16),fontsize=9,color="#c0392b")
a1.set_xlim(t.close_date.iloc[0]-pd.Timedelta(days=25), t.close_date.iloc[-1]+pd.Timedelta(days=55))
a1.grid(alpha=0.3)
a2.fill_between(t.close_date,ddp*100,0,color="#7f8c8d",alpha=0.55)
a2.set_ylabel("回撤 %"); a2.set_ylim(-20,0); a2.grid(alpha=0.3)
a2.set_xlabel("日期")
a2.annotate("最大回撤 %.1f%%"%(ddp.min()*100),(t.close_date[ddp.idxmin()],ddp.min()*100),textcoords="offset points",xytext=(8,6),fontsize=9,color="#2c3e50")
plt.tight_layout(); plt.savefig(out+"/c1_equity_dd.png"); plt.close()

# c2 monthly
tt=t.copy(); tt["m"]=tt.close_date.dt.strftime("%Y-%m")
g=tt.groupby("m").agg(pnl=("profit_abs","sum"),n=("profit_abs","size"))
prev=1000.0; rets=[]
for m,r in g.iterrows():
    end=prev+r.pnl; rets.append((end/prev-1)*100); prev=end
x=np.arange(len(g))
fig,(b1,b2)=plt.subplots(2,1,figsize=(11,6.4),sharex=True)
cols=["#27ae60" if v>0 else "#c0392b" for v in g.pnl]
b1.bar(x,g.pnl.values,color=cols)
for i,v in enumerate(g.pnl.values): b1.annotate("%+.0f"%v,(i,v),ha="center",va="bottom" if v>0 else "top",fontsize=7)
b1.axhline(0,color="k",lw=0.8); b1.set_ylabel("当月盈亏 (USDT)"); b1.grid(alpha=0.25,axis="y")
b1.set_title("每月赚/亏多少 USDT 与月度收益率（合计 %+.0f USDT）"%g.pnl.sum(),fontsize=11)
b2.bar(x,rets,color=cols)
for i,v in enumerate(rets): b2.annotate("%+.0f%%"%v,(i,v),ha="center",va="bottom" if v>0 else "top",fontsize=7)
b2.axhline(0,color="k",lw=0.8); b2.set_ylabel("月度收益率 %"); b2.grid(alpha=0.25,axis="y")
b2.set_xticks(x); b2.set_xticklabels([m[2:] for m in g.index],rotation=60,fontsize=7.5)
plt.tight_layout(); plt.savefig(out+"/c2_monthly.png"); plt.close()

# c3 per trade
fig,ax=plt.subplots(figsize=(11,5.2))
cum=t.profit_abs.cumsum().values
ax.plot(np.arange(len(t)),cum,color="#2980b9",lw=1.1,label="累计盈亏 (USDT)")
roll=pd.Series(t.profit_abs.values).rolling(100).sum()
ax.plot(np.arange(len(t)),roll,color="#e67e22",lw=1.0,ls="--",label="最近 100 笔合计")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("第几笔交易"); ax.set_ylabel("USDT")
ax.set_title("按交易笔数看的累计盈亏：%d 笔，终值 %+.0f USDT"%(len(t),cum[-1]),fontsize=11)
ax.legend(fontsize=9); ax.grid(alpha=0.3)
plt.tight_layout(); plt.savefig(out+"/c3_pertrade.png"); plt.close()

# c4 comparison bars
names=["V3 全仓复利","固定比例 12%","固定比例 20%","固定 400","固定 200（定版）"]
finals=[34300,3204,6466,4847,2978]
dds=[-91.9,-16.3,-26.2,-19.0,-14.7]
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.4))
c=["#95a5a6","#95a5a6","#95a5a6","#e67e22","#c0392b"]
a.barh(names,finals,color=c); a.set_xlabel("两年终值（1000 起）")
a.set_xlim(0,39000)
for i,v in enumerate(finals): a.annotate("%.0f"%v,(v,i),va="center",ha="left",fontsize=8)
a.set_xticks([0,10000,20000,30000]); a.set_xticklabels(["0","1万","2万","3万"])
a.set_title("两年收益对比",fontsize=10); a.grid(alpha=0.25,axis="x")
b.barh(names,[abs(x) for x in dds],color=c)
for i,v in enumerate(dds): b.annotate("%.1f%%"%v,(abs(v),i),va="center",ha="left",fontsize=8)
b.set_xlabel("最大回撤 %"); b.set_title("代价：回撤",fontsize=10); b.grid(alpha=0.25,axis="x")
fig.text(0.5,0.005,"注：固定 400 为带 60% 单笔上限的版本；无上限版 2026 单年回撤 −37.7%。V3 全仓＝单笔押全部权益。",ha="center",fontsize=7.5,color="#666")
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig(out+"/c4_compare.png"); plt.close()
print("saved", os.listdir(out))
print("final %.0f dd %.1f%% trades %d"%(eq.iloc[-1],ddp.min()*100,len(t)))
