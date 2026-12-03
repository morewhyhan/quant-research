import pandas as pd, numpy as np, json
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat2.ft")
lt=json.load(open("/mnt/d/crypto-data/okx_listtime.json")); lt={k:int(v["listTime"])/1000 for k,v in lt.items() if v.get("listTime")}
feat["M"]=pd.to_datetime(feat.month,utc=True)
feat["age_use"]=[(m.value/1e9-lt[c])/86400 if c in lt else np.nan for c,m in zip(feat.coin,feat["M"])]
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    x=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); x["entry_time"]=pd.to_datetime(x.entry_time,utc=True); s.append(x)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01"); s["year"]=s.entry_time.dt.year
d=s.merge(feat[["coin","month","age_use"]],on=["coin","month"],how="inner")
d["b"]=pd.cut(d.age_use,[0,60,180,365,730,99999],labels=["0-60天","60-180天","180-365天","365-730天",">730天"])
for yr in (2025,2026):
    t=d[d.year==yr].groupby("b",observed=True).net.agg(["mean","size"])
    print(yr, " ".join("%s n=%d %+.3f%%"%(i,r["size"],r["mean"]*100) for i,r in t.iterrows()))
