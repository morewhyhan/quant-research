
import glob,os,shutil
import pandas as pd
SRC="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
DST="/mnt/d/crypto-data/union_m"
months=[("02","2026-02-01","2026-03-01"),("03","2026-03-01","2026-04-01"),("04","2026-04-01","2026-05-01"),
        ("05","2026-05-01","2026-06-01"),("06","2026-06-01","2026-07-01"),("07","2026-07-01","2026-08-01"),
        ("08","2026-08-01","2026-09-01"),("09","2026-09-01","2026-10-01"),("10","2026-10-01","2026-11-01"),
        ("11","2026-11-01","2026-11-29")]
for m,s,e in months:
    out=f"{DST}/M{m}/futures"; os.makedirs(out,exist_ok=True)
    s=pd.Timestamp(s,tz="UTC")-pd.Timedelta(days=10); e=pd.Timestamp(e,tz="UTC")
    n=0
    for f in glob.glob(f"{SRC}/*5m-futures.feather"):
        x=pd.read_feather(f)
        x=x[(x.date>=s)&(x.date<e)]
        if len(x)<500: continue
        x.to_feather(f"{out}/{os.path.basename(f)}"); n+=1
    print(m,"pairs",n,flush=True)
print("DONE")
