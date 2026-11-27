
import glob,os
import pandas as pd
SRC="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
DST="/mnt/d/crypto-data/union_m"
segs=[("H1","2026-01-01","2026-07-01"),("H2","2026-07-01","2026-11-29")]
for name,s,e in segs:
    out=f"{DST}/{name}/futures"; os.makedirs(out,exist_ok=True)
    s=pd.Timestamp(s,tz="UTC")-pd.Timedelta(days=10); e=pd.Timestamp(e,tz="UTC")
    n=0
    for f in glob.glob(f"{SRC}/*5m-futures.feather"):
        x=pd.read_feather(f); x=x[(x.date>=s)&(x.date<e)]
        if len(x)<500: continue
        x.to_feather(f"{out}/{os.path.basename(f)}"); n+=1
    print(name,"pairs",n,flush=True)
print("DONE")
