import json, pandas as pd
q=pd.read_csv("/mnt/d/crypto-data/bin_qv_hist.csv", dtype={"month":str})
q["year"]=q.month.str[:4].astype(int)
yr=q.groupby(["symbol","year"]).agg(qv=("quote_volume","sum"), bars=("bars","sum")).reset_index()
piv_qv=yr.pivot(index="symbol", columns="year", values="qv").fillna(0)
piv_bars=yr.pivot(index="symbol", columns="year", values="bars").fillna(0)
out={}
for target, prior in [(2025,2024),(2026,2025)]:
    rank=piv_qv[prior].sort_values(ascending=False)
    rank=rank[rank>0]
    have=piv_bars[target][piv_bars[target]>=500].index
    tiers={}
    for k,(lo,hi) in enumerate([(0,200),(200,400),(400,600),(600,800)],1):
        names=list(rank.index[lo:hi])
        kept=[c for c in names if c in set(have)]
        tiers["T%d"%k]={"members":kept,"dropped_no_data":len(names)-len(kept),
                        "min_qv":float(rank.iloc[min(hi,len(rank))-1]) if len(rank)>=hi else None}
        print(target, "T%d"%k, "n=%d"%len(kept), "dropped=%d"%(len(names)-len(kept)),
              "cutoff_qv=%.2fB"%(rank.iloc[min(hi,len(rank))-1]/1e9) if len(rank)>=hi else "")
    out[str(target)]=tiers
    # overlap between tiers sanity
    print(target, "rank universe:", len(rank), "coins with data:", len(have))
json.dump(out, open("/mnt/d/crypto-data/tiers.json","w"))
print("\nsample T1 2025:", out["2025"]["T1"]["members"][:8])
print("sample T4 2025:", out["2025"]["T4"]["members"][:8])
