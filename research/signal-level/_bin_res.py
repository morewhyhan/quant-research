import glob, json, os, zipfile, pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
plt.rcParams["figure.dpi"]=130

base="/mnt/d/crypto-data/bt_b200"
rows=[]; segs=[]
for seg in sorted(os.listdir(base)):
    zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
    if not zs:
        print("NO ZIP", seg); continue
    z=zs[-1]
    with zipfile.ZipFile(z) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    st=list(d["strategy"].values())[0]
    df=pd.DataFrame(st["trades"])
    df["seg"]=seg
    rows.append(df)
    segs.append((seg,len(df),round(df.profit_abs.sum(),2),round(df.profit_ratio.mean()*100,3)))
t=pd.concat(rows,ignore_index=True)
t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
t=t.sort_values("close_date").reset_index(drop=True)
eq=1000+t.profit_abs.cumsum()
peak=eq.cummax(); dd=eq/peak-1
n=len(t); tot=eq.iloc[-1]-1000
print("SEGMENTS")
for s in segs: print("  ",s)
print("TOTAL", n, "trades  final %.2f  ret %.2f%%  maxDD %.2f%%  minEq %.2f"%(eq.iloc[-1],(eq.iloc[-1]/1000-1)*100,dd.min()*100,eq.min()))
print("win rate %.1f%%  avg/trade %.3f%%  gross win %.2f loss %.2f"%( (t.profit_ratio>0).mean()*100, t.profit_ratio.mean()*100, t.loc[t.profit_ratio>0,"profit_abs"].sum(), t.loc[t.profit_ratio<0,"profit_abs"].sum()))
print("long %d short %d"%( (~t.is_short.astype(bool)).sum(), t.is_short.astype(bool).sum()))
print("stake mean %.1f median %.1f max %.1f"%(t.stake_amount.mean(),t.stake_amount.median(),t.stake_amount.max()))
mm=eq.resample("1M").last() if False else None
tt=t.copy(); tt["m"]=tt.close_date.dt.strftime("%Y-%m")
g=tt.groupby("m").agg(pnl=("profit_abs","sum"),n=("profit_abs","size"),avg=("profit_ratio","mean"),win=("profit_ratio",lambda x:(x>0).mean()))
prev=1000.0; rets=[]
for m,r in g.iterrows():
    end=prev+r.pnl; rets.append((end/prev-1)*100); prev=end
g["ret"]=rets
print("MONTHLY"); print(g.round(2).to_string())
print("EXIT"); print(tt.groupby("exit_reason").agg(n=("profit_abs","size"),pnl=("profit_abs","sum"),avg=("profit_ratio","mean")).sort_values("pnl").round(2).to_string())

out="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/binance-monthly-2025/img"
os.makedirs(out,exist_ok=True)
fig,(a1,a2)=plt.subplots(2,1,figsize=(11,6.6),sharex=True,gridspec_kw={"height_ratios":[3,1]})
a1.plot(t.close_date,eq,color="#c0392b",lw=1.2); a1.set_yscale("log"); a1.axhline(1000,color="gray",ls=":",lw=0.9)
a1.set_title("币安 2025：固定 200 USDT + 每月滚动前 200 币池  1000 → %.0f（%+.1f%%）"%(eq.iloc[-1],(eq.iloc[-1]/1000-1)*100),fontsize=11)
a1.set_ylabel("账户权益 (USDT)"); a1.grid(alpha=0.3)
a1.annotate("起点 1000",(t.close_date.iloc[0],1000),textcoords="offset points",xytext=(6,10),fontsize=9,color="#555")
imax=eq.idxmax(); a1.annotate("最高 %.0f"%eq.max(),(t.close_date[imax],eq.max()),textcoords="offset points",xytext=(-20,16),fontsize=9,color="#c0392b")
a1.annotate("期末 %.0f"%eq.iloc[-1],(t.close_date.iloc[-1],eq.iloc[-1]),textcoords="offset points",xytext=(10,-16),fontsize=9,color="#c0392b")
lo=(dd.idxmin())
a2.fill_between(t.close_date,dd*100,0,color="#7f8c8d",alpha=0.55); a2.set_ylabel("回撤 %"); a2.grid(alpha=0.3); a2.set_xlabel("日期")
a2.set_ylim(dd.min()*100*1.15,0)
a2.annotate("最大回撤 %.1f%%"%(dd.min()*100),(t.close_date[lo],dd.min()*100),textcoords="offset points",xytext=(8,6),fontsize=9,color="#2c3e50")
plt.tight_layout(); plt.savefig(out+"/b1_equity_dd.png"); plt.close()

x=np.arange(len(g))
fig,(b1,b2)=plt.subplots(2,1,figsize=(11,6.4),sharex=True)
cols=["#27ae60" if v>0 else "#c0392b" for v in g.pnl]
b1.bar(x,g.pnl.values,color=cols)
for i,v in enumerate(g.pnl.values): b1.annotate("%+.0f"%v,(i,v),ha="center",va="bottom" if v>0 else "top",fontsize=8)
b1.axhline(0,color="black",lw=0.8); b1.set_ylabel("当月盈亏 (USDT)")
b1.set_title("币安 2025 每月盈亏与月度收益率（合计 %+.0f USDT）"%tot,fontsize=11); b1.grid(alpha=0.3,axis="y")
cols2=["#27ae60" if v>0 else "#c0392b" for v in g.ret]
b2.bar(x,g.ret.values,color=cols2)
for i,v in enumerate(g.ret.values): b2.annotate("%+.1f%%"%v,(i,v),ha="center",va="bottom" if v>0 else "top",fontsize=8)
b2.axhline(0,color="black",lw=0.8); b2.set_ylabel("当月收益率 %"); b2.grid(alpha=0.3,axis="y")
b2.set_xticks(x); b2.set_xticklabels([m[2:] for m in g.index],rotation=45)
plt.tight_layout(); plt.savefig(out+"/b2_monthly.png"); plt.close()

fig,ax=plt.subplots(figsize=(11,4.6))
cum=t.profit_abs.cumsum().values
ax.plot(np.arange(1,n+1),cum,color="#2980b9",lw=1.0,label="累计盈亏 (USDT)")
roll=pd.Series(t.profit_abs.values).rolling(100).sum()
ax.plot(np.arange(1,n+1),roll.values,color="#e67e22",lw=1.0,ls="--",label="最近 100 笔合计")
ax.axhline(0,color="black",lw=0.8); ax.set_xlabel("第几笔交易"); ax.set_ylabel("USDT")
ax.set_title("币安 2025：按交易笔数看的累计盈亏（%d 笔，终值 %+.0f USDT）"%(n,tot),fontsize=11)
ax.legend(); ax.grid(alpha=0.3)
plt.tight_layout(); plt.savefig(out+"/b3_pertrade.png"); plt.close()

ex=tt.groupby("exit_reason").profit_abs.sum().sort_values()
fig,ax=plt.subplots(figsize=(10,5))
cols=["#27ae60" if v>0 else "#c0392b" for v in ex.values]
ax.barh(np.arange(len(ex)),ex.values,color=cols)
ax.set_yticks(np.arange(len(ex))); ax.set_yticklabels(ex.index,fontsize=8)
for i,v in enumerate(ex.values): ax.annotate("%+.0f"%v,(v,i),ha="left" if v>0 else "right",va="center",fontsize=8)
ax.axvline(0,color="black",lw=0.8); ax.set_xlabel("该出场原因的累计盈亏 (USDT)")
ax.set_title("币安 2025：各出场原因赚/亏多少",fontsize=11); ax.grid(alpha=0.3,axis="x")
plt.tight_layout(); plt.savefig(out+"/b4_exit.png"); plt.close()
json.dump({"trades":n,"final":float(eq.iloc[-1]),"ret_pct":float((eq.iloc[-1]/1000-1)*100),"maxdd_pct":float(dd.min()*100),
           "win_rate":float((t.profit_ratio>0).mean()*100),"avg_pct":float(t.profit_ratio.mean()*100),
           "monthly":{m:{"pnl":float(r.pnl),"ret":float(r.ret),"n":int(r.n)} for m,r in g.iterrows()}},
          open(out+"/summary.json","w"),indent=1)
print("WROTE",out,flush=True)
