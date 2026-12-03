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
    return t
b=load("/mnt/d/crypto-data/bt_b200")
o=load("/mnt/d/crypto-data/bt_fx200", lambda s: s.startswith("y25"))
print("BN trades", len(b), "OKX trades", len(o))
# match on same pair within 15 minutes of open
b=b.sort_values("open_date").reset_index(drop=True)
o=o.sort_values("open_date").reset_index(drop=True)
o_by={}
for i,r in o.iterrows(): o_by.setdefault(r.pair, []).append(i)
used=set(); pairs=[]
for i,r in b.iterrows():
    cands=o_by.get(r.pair, [])
    best=None; bestd=None
    for j in cands:
        if j in used: continue
        d=abs((o.loc[j,"open_date"]-r.open_date).total_seconds())
        if d<=900 and (bestd is None or d<bestd): best, bestd = j, d
    if best is not None:
        used.add(best); pairs.append((i,best))
mb=np.array([p[0] for p in pairs]); mo=np.array([p[1] for p in pairs])
print("matched", len(pairs), "(%.1f%% of BN, %.1f%% of OKX)"%(len(pairs)/len(b)*100, len(pairs)/len(o)*100))
bp=b.loc[mb]; op=o.loc[mo]
print("matched: BN pnl %.1f avg %.4f%% | OKX pnl %.1f avg %.4f%%"%(
    bp.pnl.sum(), bp.profit_ratio.mean()*100, op.pnl.sum(), op.profit_ratio.mean()*100))
print("corr of per-trade profit_ratio (matched): %.3f"%bp.profit_ratio.corr(op.profit_ratio))
un_b=b.drop(index=mb); un_o=o.drop(index=list(used))
print("unmatched BN %d trades pnl %.1f (avg %.4f%%)"%(len(un_b),un_b.pnl.sum(),un_b.profit_ratio.mean()*100))
print("unmatched OKX %d trades pnl %.1f (avg %.4f%%)"%(len(un_o),un_o.pnl.sum(),un_o.profit_ratio.mean()*100))
print("\nBN total %.1f  OKX total %.1f"%(b.pnl.sum(), o.pnl.sum()))
print("\nmatched same-side share: %.1f%%"%((bp.is_short==op.is_short).mean()*100))
print("matched profit_ratio diff mean %.4f pp, sd %.3f"%( (bp.profit_ratio-op.profit_ratio).mean()*100, (bp.profit_ratio-op.profit_ratio).std()*100))
# per coin divergence on same coin
gb=b.groupby("pair").pnl.sum(); go=o.groupby("pair").pnl.sum()
j=pd.concat([gb.rename("bn"),go.rename("ok")],axis=1,join="inner")
print("\ncoins both: %d | corr of per-coin pnl %.3f"%(len(j), j.bn.corr(j.ok)))
print("sign agreement: %.1f%%"%(((j.bn>0)==(j.ok>0)).mean()*100))
j.to_csv("/mnt/d/crypto-data/coin_pnl_both2.csv")
