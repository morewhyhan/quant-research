import os,json
import pandas as pd
BASE="/mnt/c/Users/why/Desktop/ft_userdata"
SRC=[f"{BASE}/user_data/data/okx_2026_combined/futures",f"{BASE}/user_data/data/okx_2026_tail/futures"]
OUT=f"{BASE}/user_data/data/okx_2026_full/futures"
os.makedirs(OUT,exist_ok=True)
cfg=json.load(open(f"{BASE}/quant-research/data/private/live-replica/config.json"))
wl=cfg["exchange"]["pair_whitelist"]
ok=[];miss=[]
for p in wl:
    b=p.split("/")[0]; n=f"{b}_USDT_USDT-5m-futures.feather"
    dfs=[]
    for s in SRC:
        f=os.path.join(s,n)
        if os.path.exists(f) and os.path.getsize(f)>10000:
            try:
                x=pd.read_feather(f)
                if len(x): dfs.append(x)
            except Exception as e: print("ERR",n,s,e)
    if not dfs: miss.append(b); continue
    d=pd.concat(dfs,ignore_index=True).drop_duplicates(subset=["date"]).sort_values("date")
    d.to_feather(os.path.join(OUT,n))
    ok.append((b,d.date.min(),d.date.max(),len(d)))
print(f"merged {len(ok)}  missing {len(miss)}")
print("missing:", ",".join(miss))
bad=[x for x in ok if x[1]>pd.Timestamp("2026-01-05",tz="UTC") or x[2]<pd.Timestamp("2026-11-20",tz="UTC")]
print(f"覆盖不足 {len(bad)}:")
for b,a,z,n in bad[:40]: print(f"  {b:12s} {a.date()} ~ {z.date()} {n}")
full=[x for x in ok if x[1]<=pd.Timestamp("2026-01-05",tz="UTC") and x[2]>=pd.Timestamp("2026-11-20",tz="UTC")]
print(f"完整覆盖 {len(full)} 币")
