import json,glob,os,zipfile,pandas as pd
rows=[]
for tag in [f"y25M{i:02d}" for i in range(1,13)]+[f"y26M{i:02d}" for i in range(1,12)]:
    fs=sorted(glob.glob(f"/mnt/d/crypto-data/bt_v3m/{tag}/*.zip"),key=os.path.getmtime)
    if not fs: print(tag,"MISSING"); continue
    z=zipfile.ZipFile(fs[-1]); nm=[n for n in z.namelist() if n.endswith(".json") and "backtest-result" in n][0]
    d=json.loads(z.read(nm)); s=list(d["strategy"].values())[0]
    t=pd.DataFrame(s["trades"])
    if not len(t): print(tag,"no trades"); continue
    end=t.close_timestamp.max()
    forced=((end-t.close_timestamp)<6*60*1000).sum()
    dur=(t.close_timestamp-t.open_timestamp)/3600000
    rows.append((tag,len(t),forced,round(dur.median(),1),round(dur.max()/24,1),round(t.profit_ratio.sum()*100,1)))
print(f"{'tag':8} {'n':>4} {'forced':>6} {'med_h':>6} {'max_d':>6} {'sum%':>8}")
for r in rows: print(f"{r[0]:8} {r[1]:4d} {r[2]:6d} {r[3]:6} {r[4]:6} {r[5]:8}")
