
import zipfile,json,glob,os
import numpy as np,pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/d/crypto-data/frac2026"
os.makedirs(OUT,exist_ok=True)

def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
        return None
    t=pd.DataFrame(ft(d))
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True,format="mixed")
    t=t.sort_values("close_date").reset_index(drop=True)
    t["open_date"]=pd.to_datetime(t["open_date"],utc=True,format="mixed")
    return t

runs={
 "20% 仓":sorted(glob.glob("/mnt/d/crypto-data/bt_f20_2026/*.zip"))[-1],
 "40% 仓":sorted(glob.glob("/mnt/d/crypto-data/bt_f40n_2026/*.zip"))[-1],
}
D={k:load(v) for k,v in runs.items()}
print({k:(len(v),round(v.profit_abs.sum(),1)) for k,v in D.items()})

def curve(t,start=1000.0):
    eq=start+np.cumsum(t.profit_abs.values)
    return pd.Series(eq,index=t.close_date.values)

info={}
for k,t in D.items():
    eq=curve(t); peak=np.maximum.accumulate(eq.values); dd=1-eq.values/peak
    start=1000.0
    m=pd.Series(eq.values,index=eq.index).resample("1ME").last()
    m0=pd.concat([pd.Series([start],index=[eq.index[0]-pd.Timedelta(days=1)]),m]).dropna()
    mret=m0.pct_change().dropna()*100
    mpnl=m0.diff().dropna()
    r=t.profit_abs.values/ (start+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]]))
    info[k]=dict(t=t,eq=eq,dd=dd,mret=mret,mpnl=mpnl,r=r,
        final=eq.values[-1],ret=eq.values[-1]/start-1,mdd=dd.max(),
        worst_m=mret.min(),pos_m=(mret>0).mean(),sharpe=np.mean(r)/np.std(r)*np.sqrt(len(r)),
        under=(dd>0).mean())

# ---- chart 1: equity log + drawdown ----
fig,ax=plt.subplots(2,1,figsize=(13,8),height_ratios=[2,1],sharex=True)
cols={"20% 仓":"#1f77b4","40% 仓":"#d62728"}
for k,d in info.items():
    ax[0].plot(d["eq"].index,d["eq"].values,color=cols[k],lw=1.4,
               label=f'{k}  终值 {d["final"]:.0f}  ({d["ret"]*100:+.0f}%)')
    ax[1].fill_between(d["eq"].index,-d["dd"]*100,0,color=cols[k],alpha=.35,label=f'最大回撤 {d["mdd"]*100:.1f}%')
ax[0].set_yscale("log"); ax[0].axhline(1000,ls=":",c="gray",lw=1)
ax[0].set_ylabel("账户权益 (USDT, 对数)"); ax[0].legend(loc="upper left")
ax[0].set_title("2026 全年回测（2025 成交额前 200 币池，1000 USDT 起，无地板）：20% 仓位 vs 40% 仓位")
ax[1].set_ylabel("回撤 %"); ax[1].legend(loc="lower left")
ax[1].set_xlabel("日期")
fig.tight_layout(); fig.savefig(OUT+"/c1_equity_dd.png",dpi=140); plt.close(fig)

# ---- chart 2: monthly ----
ks=list(info.keys())
months=info[ks[0]]["mret"].index
x=np.arange(len(months)); w=0.38
fig,ax=plt.subplots(2,1,figsize=(13,8))
for i,k in enumerate(ks):
    v=[info[k]["mret"].get(m,np.nan) for m in months]
    ax[0].bar(x+(i-0.5)*w,v,w,label=k,color=cols[k],alpha=.85)
for i,k in enumerate(ks):
    v=[info[k]["mpnl"].get(m,np.nan) for m in months]
    ax[1].bar(x+(i-0.5)*w,v,w,label=k,color=cols[k],alpha=.85)
for a,t in ((ax[0],"月度收益率 %"),(ax[1],"月度盈亏 (USDT)")):
    a.set_xticks(x); a.set_xticklabels([m.strftime("%y-%m") for m in months],rotation=45)
    a.set_ylabel(t); a.legend(); a.axhline(0,c="k",lw=.8)
ax[0].set_title("月度对比：同一个币池、同一份信号，只是仓位不同")
fig.tight_layout(); fig.savefig(OUT+"/c2_monthly.png",dpi=140); plt.close(fig)

# ---- chart 3: per-trade cumulative ----
fig,ax=plt.subplots(figsize=(13,5.5))
for k,d in info.items():
    ax.plot(np.arange(len(d["t"])),np.cumsum(d["t"].profit_abs.values),color=cols[k],lw=1.3,label=f'{k}（{len(d["t"])} 笔）')
ax.axhline(0,c="k",lw=.8)
ax.set_xlabel("第几笔交易"); ax.set_ylabel("累计盈亏 (USDT)")
ax.set_title("按交易笔数看的累计盈亏（起点 0）")
ax.legend(); fig.tight_layout(); fig.savefig(OUT+"/c3_pertrade.png",dpi=140); plt.close(fig)

# ---- chart 4: bootstrap fan ----
rng=np.random.default_rng(11)
fig,ax=plt.subplots(1,2,figsize=(14,5.5),sharey=True)
for i,k in enumerate(ks):
    r=info[k]["r"]; N=len(r); paths=500
    S=np.empty((paths,N))
    for p in range(paths):
        S[p]=np.cumprod(1+rng.choice(r,N,replace=True))
    q=np.percentile(S,[10,50,90],axis=0)*1000
    x=np.arange(N)
    ax[i].fill_between(x,q[0],q[2],color=cols[k],alpha=.25,label="10–90 分位")
    ax[i].plot(x,q[1],color=cols[k],lw=1.6,label="中位数")
    ax[i].plot(x,np.cumprod(1+r)*1000,color="k",lw=.9,ls="--",label="实际这条路径")
    ax[i].set_yscale("log"); ax[i].set_title(f"{k}：500 次重抽样的可能路径"); ax[i].set_xlabel("第几笔交易")
    ax[i].legend()
ax[0].set_ylabel("权益 (USDT, 对数)")
fig.tight_layout(); fig.savefig(OUT+"/c4_fan.png",dpi=140); plt.close(fig)

# ---- chart 5: key stats bar ----
fig,ax=plt.subplots(1,3,figsize=(14,4.2))
labels=["年收益 %","最大回撤 %","最差单月 %"]
vals=[[info[k]["ret"]*100 for k in ks],[-info[k]["mdd"]*100 for k in ks],[info[k]["worst_m"] for k in ks]]
for j,(a_,v) in enumerate(zip(ax,vals)):
    a_.bar(ks,v,color=[cols[k] for k in ks],alpha=.85)
    for i_,val in enumerate(v): a_.text(i_,val,f"{val:.1f}",ha="center",va="bottom" if val>=0 else "top",fontsize=10)
    a_.set_title(labels[j]); a_.axhline(0,c="k",lw=.8)
fig.suptitle("关键指标对比",fontsize=13)
fig.tight_layout(); fig.savefig(OUT+"/c5_stats.png",dpi=140); plt.close(fig)

# ---- summary ----
lines=[]
lines.append("| 指标 | 20% 仓 | 40% 仓 |")
lines.append("| --- | ---: | ---: |")
def row(name,f):
    lines.append(f"| {name} | {f(info[ks[0]])} | {f(info[ks[1]])} |")
row("笔数",lambda d:len(d["t"]))
row("终值 (USDT)",lambda d:f'{d["final"]:.0f}')
row("总收益",lambda d:f'{d["ret"]*100:+.0f}%')
row("最大回撤",lambda d:f'{d["mdd"]*100:.1f}%')
row("最差单月",lambda d:f'{d["worst_m"]:.1f}%')
row("盈利月占比",lambda d:f'{d["pos_m"]*100:.0f}%')
row("胜率",lambda d:f'{(d["t"].profit_ratio>0).mean()*100:.1f}%')
row("每笔均值",lambda d:f'{d["t"].profit_ratio.mean()*100:+.3f}%')
row("单笔 Sharpe",lambda d:f'{d["sharpe"]:.2f}')
row("水下时间占比",lambda d:f'{d["under"]*100:.0f}%')
open(OUT+"/summary.md","w").write("\n".join(lines))
print("\n".join(lines))
