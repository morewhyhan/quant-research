
import pandas as pd,glob,os
root="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_pool/futures/"
rows=[]
for f in glob.glob(root+"*.feather"):
    s=os.path.basename(f).split("-")[0].replace("_USDT_USDT","")
    import pyarrow.feather as pf
    t=pf.read_table(f,columns=["date"]).to_pandas()
    rows.append((s,len(t),t.date.min(),t.date.max()))
d=pd.DataFrame(rows,columns=["sym","rows","lo","hi"])
print("lo distribution:"); print(d.lo.dt.strftime("%Y-%m").value_counts().sort_index().to_string())
print("hi distribution:"); print(d.hi.dt.strftime("%Y-%m-%d").value_counts().sort_index().tail(12).to_string())
print("late start (>2026-02):",(d.lo>pd.Timestamp("2026-02-01",tz="UTC")).sum())
print("early end (<2026-11-01):",(d.hi<pd.Timestamp("2026-11-01",tz="UTC")).sum())
