import json,zipfile,glob,io,os
import pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
FUT="/mnt/d/crypto-data/binance-um-5m/futures"
def load_zip(z):
    with zipfile.ZipFile(z) as f:
        jn=[n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]
        d=json.loads(f.read(jn))
        wf=[n for n in f.namelist() if "wallet" in n][0]
        w=pd.read_feather(io.BytesIO(f.read(wf)))
    st=d["strategy"]
    if "trades" not in st:
        k=[x for x in st if isinstance(st[x],dict) and "trades" in st[x]][0]; st=st[k]
    tr=pd.DataFrame(st["trades"])
    w["date"]=pd.to_datetime(w["date"],utc=True)
    return tr,w
def daily_close(sym):
    p=f"{FUT}/{sym[:-4]}_USDT_USDT-5m-futures.feather"
    if not os.path.exists(p): return None
    d=pd.read_feather(p,columns=["date","close"]).set_index("date")["close"]
    return d.resample("1D").last()
def analyze(tag,tr,w,extra=()):
    eq=w.set_index("date")["total_quote"].resample("1D").last().dropna()
    r=eq.pct_change().dropna()
    btc=daily_close("BTCUSDT").reindex(r.index)
    rb=btc.pct_change()
    m=r.index.to_series().between(r.index[0],r.index[-1])
    pairs=sorted(set(tr["pair"])) if len(tr) else []
    alt=[]
    for p in pairs:
        c=daily_close(p)
        if c is None: continue
        alt.append(c.reindex(r.index).pct_change())
    A=pd.concat(alt,axis=1).mean(axis=1) if alt else None
    out=[f"== {tag}  {r.index[0].date()}~{r.index[-1].date()}  n={len(r)}天  交易={len(tr)} 币对={len(pairs)}",
         f"   区间总收益 {(eq.iloc[-1]/eq.iloc[0]-1)*100:+.2f}%  BTC {(btc.iloc[-1]/btc.iloc[0]-1)*100:+.2f}%"]
    def rep(name,x):
        ok=r.notna()&x.notna()
        rr,xx=r[ok],x[ok]
        c=np.corrcoef(rr,xx)[0,1]; b=np.polyfit(xx,rr,1)[0]
        out.append(f"   与{name}: 相关 {c:+.3f}  beta {b:+.3f}  R2 {c*c:.3f}")
        return rr,xx
    rr,rb2=rep("BTC日收益",rb)
    up=rb2>0; dn=rb2<0
    out.append(f"   BTC涨的{up.sum()}天: 策略日均 {rr[up].mean()*100:+.3f}%  累计 {(1+rr[up]).prod()-1:+.1%}")
    out.append(f"   BTC跌的{dn.sum()}天: 策略日均 {rr[dn].mean()*100:+.3f}%  累计 {(1+rr[dn]).prod()-1:+.1%}")
    if A is not None:
        ra=A.reindex(rr.index)
        rep("山寨等权",ra)
        ok=rr.notna()&ra.notna()
        ex=(rr[ok]-ra[ok])
        out.append(f"   超额(策略-山寨等权) 日均 {ex.mean()*100:+.3f}%  年化波动 {ex.std()*np.sqrt(365)*100:.1f}%")
    roll=r.rolling(30).corr(rb)
    out.append(f"   30日滚动相关: 中位 {roll.median():+.3f}  区间 [{roll.min():+.3f},{roll.max():+.3f}]  正相关占比 {(roll>0).mean()*100:.0f}%")
    print("\n".join(out)); return eq,r
for z,tag in [("/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip","2026全年"),
              ("/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip","2025全年"),
              (sorted(glob.glob("/mnt/d/crypto-data/bt_rep2/*.zip"))[-1],"实盘同窗口复现")]:
    try:
        tr,w=load_zip(z); analyze(tag,tr,w)
    except Exception as e: print(tag,"ERR",e)
