import glob, json, os, zipfile, pandas as pd, numpy as np
def load(base, seg_filter=None):
    rows=[]
    for seg in sorted(os.listdir(base)):
        if seg_filter and not seg_filter(seg): continue
        zs=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
        if not zs: continue
        with zipfile.ZipFile(zs[-1]) as f:
            d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
        st=list(d["strategy"].values())[0]
        df=pd.DataFrame(st["trades"]); df["seg"]=seg; rows.append(df)
    t=pd.concat(rows,ignore_index=True)
    t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
    t["pnl"]=t.stake_amount*t.profit_ratio
    return t.sort_values("open_date").reset_index(drop=True)
b=load("/mnt/d/crypto-data/bt_b200")
o=load("/mnt/d/crypto-data/bt_fx200", lambda s: s.startswith("y25"))
o_by={}
for i,r in o.iterrows(): o_by.setdefault(r.pair, []).append(i)
used=set(); pairs=[]
for i,r in b.iterrows():
    best=None; bestd=None
    for j in o_by.get(r.pair, []):
        if j in used: continue
        d=abs((o.loc[j,"open_date"]-r.open_date).total_seconds())
        if d<=900 and (bestd is None or d<bestd): best,bestd=j,d
    if best is not None: used.add(best); pairs.append((i,best))
mb=[p[0] for p in pairs]; mo=[p[1] for p in pairs]
bp=b.loc[mb].reset_index(drop=True); op=o.loc[mo].reset_index(drop=True)
print("matched %d (%.1f%% of BN, %.1f%% of OKX)"%(len(pairs),len(pairs)/len(b)*100,len(pairs)/len(o)*100))
print("matched same side %.1f%% | profit_ratio corr %.3f | mean diff %.3f pp"%(
  (bp.is_short.values==op.is_short.values).mean()*100, bp.profit_ratio.corr(op.profit_ratio),
  (bp.profit_ratio-op.profit_ratio).mean()*100))
print("matched avg: BN %.4f%% OKX %.4f%%"%(bp.profit_ratio.mean()*100, op.profit_ratio.mean()*100))
un_b=b.drop(index=mb); un_o=o.drop(index=list(used))
print("unmatched: BN %d (avg %.4f%%, total %.1f) | OKX %d (avg %.4f%%, total %.1f)"%(
  len(un_b),un_b.profit_ratio.mean()*100,un_b.pnl.sum(),len(un_o),un_o.profit_ratio.mean()*100,un_o.pnl.sum()))
# occupancy
days=365
for name,t in (("BN",b),("OKX",o)):
    dur=(t.close_date-t.open_date).dt.total_seconds().sum()/86400
    print("%s: trades %d, trades/day %.2f, avg hold %s, time in market %.1f%%, pnl per exposure-day %.2f USDT"%(
      name,len(t),len(t)/days,str(pd.to_timedelta((t.close_date-t.open_date).mean())).split(".")[0],
      dur/days*100, t.pnl.sum()/dur))
# exit mix side by side
m=pd.concat([b.groupby("exit_reason").agg(bn_n=("pnl","size"),bn_pnl=("pnl","sum")).fillna(0),
             o.groupby("exit_reason").agg(ok_n=("pnl","size"),ok_pnl=("pnl","sum")).fillna(0)],axis=1).fillna(0)
print("\nEXIT MIX"); print(m.round(1).to_string())
j=pd.concat([b.groupby("pair").pnl.sum().rename("bn"), o.groupby("pair").pnl.sum().rename("ok")],axis=1,join="inner")
print("\ncoins both %d | per-coin pnl corr %.3f | sign agreement %.1f%%"%(len(j),j.bn.corr(j.ok),((j.bn>0)==(j.ok>0)).mean()*100))
