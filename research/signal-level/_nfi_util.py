
import os, glob, zipfile, json, pandas as pd
D="/mnt/d/crypto-data/bt_nfi25m5"
rows=[]
for m in range(1,13):
    zs=sorted(glob.glob(os.path.join(D,"M%02d"%m,"backtest-result-*.zip")), key=os.path.getmtime)
    with zipfile.ZipFile(zs[-1]) as zf:
        jn=[n for n in zf.namelist() if n.endswith(".json") and "config" not in n][0]
        js=json.loads(zf.read(jn))
    v=list(js["strategy"].values())[0]
    tr=pd.DataFrame(v.get("trades",[]))
    if not len(tr): continue
    tr["od"]=pd.to_datetime(tr["open_date"]); tr["cd"]=pd.to_datetime(tr["close_date"])
    dur=(tr["cd"]-tr["od"]).dt.total_seconds().sum()
    span=(tr["cd"].max()-tr["od"].min()).total_seconds()
    # overlap-based utilization: merge intervals
    iv=sorted(zip(tr["od"],tr["cd"]))
    merged=[]
    for a,b in iv:
        if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    busy=sum((b-a).total_seconds() for a,b in merged)
    rows.append((m,len(tr),busy/span*100 if span else 0, dur/span, span/86400))
print("%-3s %5s %8s %8s %8s"%("mon","n","busy%","slotsUsed","days"))
for r in rows: print("%02d  %5d %7.1f%% %8.2f %8.1f"%(r[0],r[1],r[2],r[3],r[4]))
