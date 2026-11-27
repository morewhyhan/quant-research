
import zipfile,json,glob,os
import numpy as np,pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False

def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))

MON=["01","02","03","04","05","06","07","08","09","10","11"]
rows=[]
for m in MON:
    zs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_month/M{m}/*.zip"))
    t=load(zs[-1]).sort_values("close_date").reset_index(drop=True)
    eqb=1000.0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    t["mult"]=(t.stake_amount.values/eqb)/0.20
    t["month"]=m; rows.append(t)
T=pd.concat(rows,ignore_index=True)

def build(f):
    eq0=1000.0; path=[(pd.Timestamp("2026-01-01",tz="UTC"),eq0)]
    mret={}
    for m in MON:
        t=T[T.month==m]
        r=t.profit_ratio.values*np.minimum(f*t.mult.values,0.60)
        eqs=eq0*np.cumprod(1+r)
        path.extend(zip(t.close_date,eqs))
        mret[m]=eqs[-1]/eq0-1
        eq0=eqs[-1]
    s=pd.Series([p[1] for p in path],index=pd.DatetimeIndex([p[0] for p in path]))
    d=s.resample("1D").last().dropna()
    dd=(1-d/d.cummax()).max()
    return s,d,dict(终值=s.iloc[-1],总收益=s.iloc[-1]/1000-1,最大回撤=dd,笔数=len(T),
                    胜率=(T.profit_ratio*np.minimum(f*T.mult,0.60)>0).mean(),水下=(d<d.cummax()).mean()),mret

res={}
for f in (0.20,0.40):
    res[f]=build(f)
    st=res[f][2]
    print("f=%.2f 终值 %.0f (%.1f%%) 回撤 %.1f%% 笔数 %d 胜率 %.1f%% 水下 %.0f%%"%(
        f,st["终值"],st["总收益"]*100,st["最大回撤"]*100,st["笔数"],st["胜率"]*100,st["水下"]*100))
mon=pd.DataFrame({f"f{f:.2f}":res[f][3] for f in (0.20,0.40)})
print((mon*100).round(1).to_string())

OUT="/mnt/d/crypto-data/frac2026"
for f in (0.20,0.40):
    print("chk",f,"maxDD",round(res[f][2]["最大回撤"]*100,1))
fig,ax=plt.subplots(2,1,figsize=(14,9),sharex=True,gridspec_kw={"height_ratios":[3,1]})
for f,c,l in ((0.20,"#1f77b4","20% 仓"),(0.40,"#d62728","40% 仓")):
    s=res[f][0]; st=res[f][2]
    ax[0].plot(s.index,s.values,color=c,lw=1.2,label=f"{l} 终值 {s.iloc[-1]:.0f}（{st['总收益']*100:+.0f}%） 回撤 {st['最大回撤']*100:.0f}%")
    ax[1].fill_between(s.index,0,-(1-s/np.maximum.accumulate(s))*100,color=c,alpha=.35)
ax[0].set_yscale("log"); ax[0].set_ylabel("账户权益（USDT，对数）"); ax[0].legend(loc="upper left")
ax[0].set_title("2026（每月末按过去 30 天成交额重排前 200 币池，1000 起，无地板）：20% vs 40% 仓")
ax[0].grid(alpha=.3); ax[1].set_ylabel("回撤 %"); ax[1].grid(alpha=.3)
plt.tight_layout(); plt.savefig(f"{OUT}/m1_dyn.png",dpi=110); plt.close()

fig,ax=plt.subplots(figsize=(13,5))
x=np.arange(len(mon)); w=0.38
ax.bar(x-w/2,mon["f0.20"]*100,w,label="20% 仓",color="#1f77b4")
ax.bar(x+w/2,mon["f0.40"]*100,w,label="40% 仓",color="#d62728")
ax.set_xticks(x); ax.set_xticklabels([f"26-{m}" for m in mon.index]); ax.axhline(0,color="k",lw=.8)
ax.set_ylabel("当月收益率 %"); ax.set_title("2026 逐月（动态币池）：20% 与 40% 仓"); ax.legend(); ax.grid(alpha=.3,axis="y")
for i,(a,b) in enumerate(zip(mon["f0.20"],mon["f0.40"])):
    ax.text(i-w/2,a*100,f"{a*100:+.0f}",ha="center",va="bottom" if a>0 else "top",fontsize=8)
    ax.text(i+w/2,b*100,f"{b*100:+.0f}",ha="center",va="bottom" if b>0 else "top",fontsize=8)
plt.tight_layout(); plt.savefig(f"{OUT}/m2_month.png",dpi=110); plt.close()

T.to_feather("/mnt/d/crypto-data/bt_month/dyn_trades.feather")
mon.to_csv("/mnt/d/crypto-data/bt_month/dyn_monthly.csv")
print("saved")
