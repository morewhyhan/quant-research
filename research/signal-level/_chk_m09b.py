import json,glob,os,zipfile,pandas as pd
for tag in ["y25M08","y25M09","y25M10","y25M11"]:
    f=sorted(glob.glob(f"/mnt/d/crypto-data/bt_v3m/{tag}/*.zip"),key=os.path.getmtime)[-1]
    z=zipfile.ZipFile(f); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
    d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
    t=pd.DataFrame(s["trades"])
    col=[c for c in t.columns if c.startswith("open_date")][0]
    t["od"]=pd.to_datetime(t[col])
    print(tag,len(t),"pairs",t.pair.nunique(),"days",t.od.dt.date.nunique(),"span",(t.od.max()-t.od.min()).days)
