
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
rows=[]; monthly=[]
eqf=1.0
paths={"0.20":[1.0],"0.40":[1.0]}; idx=[pd.Timestamp("2026-01-01",tz="UTC")]
for m in MON:
    zs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_month/M{m}/*.zip"))
    if not zs: print("missing",m); continue
    t=load(zs[-1]).sort_values("close_date").reset_index(drop=True)
    eqb=1000.0+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    mult=(t.stake_amount.values/eqb)/0.20
    t["mult"]=mult; t["month"]=m
    rows.append(t)
    # 月度
    for f in (0.20,0.40):
        r=t.profit_ratio.values*np.minimum(f*mult,0.60)
        cum=np.cumprod(1+r)
        paths[f"{f:.2f}"].extend((eqf*cum).tolist()); idx.extend(list(t.close_date))
        monthly.append((m,f,float(cum[-1]-1)))
        if f==0.40: pass
    # eqf 只推进一次（用 f=0.20 的交易序列，两者序列相同）
    r02=t.profit_ratio.values*np.minimum(0.20*mult,0.60)
    eqf*=float(np.prod(1+r02))
T=pd.concat(rows,ignore_index=True)
print("总笔数",len(T),"月份",T.month.nunique())
mon=pd.DataFrame(monthly,columns=["month","f","ret"]).pivot(index="month",columns="f",values="ret")
mon.columns=["0.20","0.40"]
mon["20%累计"]=(1+mon["0.20"]).cumprod()-1
mon["40%累计"]=(1+mon["0.40"]).cumprod()-1
print((mon*100).round(2).to_string())

def stats(f,col):
    r=T.profit_ratio.values*np.minimum(f*T.mult.values,0.60)
    p=paths[f"{f:.2f}"]
    eq=np.array(p); peak=np.maximum.accumulate(eq); dd=(1-eq/peak).max()
    # 日频
    s=pd.Series(eq,index=pd.DatetimeIndex(idx)).resample("1D").last().dropna()
    return dict(终值=eq[-1],总收益=eq[-1]-1,最大回撤=dd,笔数=len(r),每笔=r.mean(),
                胜率=(r>0).mean(),盈亏比=r[r>0].mean()/-r[r<0].mean(),水下午=(s<s.cummax()).mean())
for f in (0.20,0.40):
    st=stats(f,"x")
    print("\nf=%.2f 终值 %.0f (%.1f%%) 回撤 %.1f%% 笔数 %d 每笔 %.3f%% 胜率 %.1f%% 盈亏比 %.2f 水下 %.0f%%"%(
        f,st["终值"]*1000,st["总收益"]*100,st["最大回撤"]*100,st["笔数"],st["每笔"]*100,st["胜率"]*100,st["盈亏比"],st["水下午"]*100))

OUT="/mnt/d/crypto-data/frac2026"
os.makedirs(OUT,exist_ok=True)
# 图：动态池 20 vs 40
fig,ax=plt.subplots(2,1,figsize=(14,9),sharex=True,gridspec_kw={"height_ratios":[3,1]})
for f,c,l in ((0.20,"#1f77b4","20% 仓"),(0.40,"#d62728","40% 仓")):
    p=np.array(paths[f"{f:.2f}"])*1000
    ax[0].plot(idx,p,color=c,lw=1.3,label=f"{l} 终值 {p[-1]:.0f} ({(p[-1]/1000-1)*100:+.0f}%)")
    ax[1].fill_between(idx,0,-(1-p/np.maximum.accumulate(p))*100,color=c,alpha=.35)
ax[0].set_yscale("log"); ax[0].set_ylabel("账户权益（USDT，对数）"); ax[0].legend(loc="upper left")
ax[0].set_title("2026 全年（每月末按成交额重排前 200 币池，1000 起，无地板）：20% vs 40% 仓")
ax[0].grid(alpha=.3); ax[1].set_ylabel("回撤 %"); ax[1].grid(alpha=.3)
for f in (0.20,0.40):
    p=np.array(paths[f"{f:.2f}"]); d=(1-p/np.maximum.accumulate(p)).max()*100
    print("maxDD",f,round(d,1))
plt.tight_layout(); plt.savefig(f"{OUT}/m1_dyn.png",dpi=110); plt.close()

fig,ax=plt.subplots(figsize=(13,5))
x=np.arange(len(mon)); w=0.38
ax.bar(x-w/2,mon["0.20"]*100,w,label="20% 仓",color="#1f77b4")
ax.bar(x+w/2,mon["0.40"]*100,w,label="40% 仓",color="#d62728")
ax.set_xticks(x); ax.set_xticklabels([f"26-{m}" for m in mon.index]); ax.axhline(0,color="k",lw=.8)
ax.set_ylabel("当月收益率 %"); ax.set_title("2026 逐月（动态币池）：20% 与 40% 仓"); ax.legend(); ax.grid(alpha=.3,axis="y")
for i,(a,b) in enumerate(zip(mon["0.20"],mon["0.40"])):
    ax.text(i-w/2,a*100,f"{a*100:+.0f}",ha="center",va="bottom" if a>0 else "top",fontsize=8)
    ax.text(i+w/2,b*100,f"{b*100:+.0f}",ha="center",va="bottom" if b>0 else "top",fontsize=8)
plt.tight_layout(); plt.savefig(f"{OUT}/m2_month.png",dpi=110); plt.close()

T.to_feather("/mnt/d/crypto-data/bt_month/dyn_trades.feather")
mon.to_csv("/mnt/d/crypto-data/bt_month/dyn_monthly.csv")
print("saved")
