import json, pandas as pd
q=pd.read_csv("/mnt/d/crypto-data/bin_qv_hist.csv", dtype={"month":str})
q["year"]=q.month.str[:4].astype(int)
yr=q.groupby(["symbol","year"]).agg(qv=("quote_volume","sum"), bars=("bars","sum")).reset_index()
piv_qv=yr.pivot(index="symbol", columns="year", values="qv").fillna(0)
piv_bars=yr.pivot(index="symbol", columns="year", values="bars").fillna(0)
out={}
for target, prior in [(2025,2024),(2026,2025)]:
    rank=piv_qv[prior].sort_values(ascending=False); rank=rank[rank>0]
    have=set(piv_bars[target][piv_bars[target]>=500].index)
    tiers={}; i=0; k=1
    while i < len(rank):
        chunk=list(rank.index[i:i+200])
        kept=[c for c in chunk if c in have]
        cut=float(rank.iloc[min(i+199, len(rank)-1)])
        tiers["T%d"%k]={"members":kept,"rank_lo":i+1,"rank_hi":i+len(chunk),
                        "dropped_no_data":len(chunk)-len(kept),"cutoff_qv_bn":round(cut/1e9,2)}
        print(target,"T%d"%k,"rank %d-%d"%(i+1,i+len(chunk)),"n=%d"%len(kept),
              "dropped=%d"%(len(chunk)-len(kept)),"cutoff %.2fB"%(cut/1e9))
        i+=200; k+=1
    out[str(target)]=tiers
    print(target,"universe=%d"%len(rank))
json.dump(out, open("/mnt/d/crypto-data/tiers.json","w"))
for y in out:
    for t in out[y]:
        print(y,t,"first5:",out[y][t]["members"][:5])
