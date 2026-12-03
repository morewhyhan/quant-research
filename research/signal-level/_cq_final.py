import pandas as pd, numpy as np, json
from scipy.stats import spearmanr
F=["qv30","qv_sd","vol30","ret30","dd30","rng30","amp30","spike30","beta_btc","age_use","rev1","rev4","spike_vol"]
feat=pd.read_feather("/mnt/d/crypto-data/coin_feat2.ft")
rev=pd.read_feather("/mnt/d/crypto-data/coin_rev2.ft")[["coin","month","rev1","rev4","spike_vol"]]
feat=feat.merge(rev,on=["coin","month"],how="left")
lt=json.load(open("/mnt/d/crypto-data/okx_listtime.json"))
lt={k:int(v["listTime"])/1000 for k,v in lt.items() if v.get("listTime")}
feat["M"]=pd.to_datetime(feat.month,utc=True)
feat["age_use"]=[(m.value/1e9-lt[c])/86400 if c in lt else np.nan for c,m in zip(feat.coin,feat["M"])]
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    x=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); x["entry_time"]=pd.to_datetime(x.entry_time,utc=True); s.append(x)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False)
s["month"]=s.entry_time.dt.strftime("%Y-%m-01"); s["year"]=s.entry_time.dt.year
cm=s.groupby(["coin","month","year"]).agg(n=("net","size"),ev=("net","mean")).reset_index()
cm=cm.merge(feat,on=["coin","month"],how="inner")
print("coin-months",len(cm),"of which n>=3",(cm.n>=3).sum())
print("\n== A. 逐月横截面 IC (n>=3 signals per coin)")
hdr="%-10s %8s %8s %6s %6s"%("feature","IC2025","IC2026","t25","t26")
print(hdr)
for f in F:
    out=[]
    for yr in (2025,2026):
        ics=[]
        for m,g in cm[(cm.year==yr)&(cm.n>=3)].groupby("month"):
            v=g[[f,"ev"]].dropna()
            if len(v)<20: continue
            ics.append(spearmanr(v[f],v.ev).statistic)
        ics=np.array(ics)
        out.append((len(ics),ics.mean() if len(ics) else np.nan, (ics.mean()/ics.std()*np.sqrt(len(ics))) if len(ics)>2 else np.nan))
    print("%-10s %+8.3f %+8.3f %+6.2f %+6.2f  (months %d/%d)"%(f,out[0][1],out[1][1],out[0][2],out[1][2],out[0][0],out[1][0]))
print("\n== B. 逐笔五分位 (trade level)")
d=s.merge(feat,on=["coin","month"],how="inner")
for f in F:
    line="%-10s"%f
    for yr in (2025,2026):
        g=d[d.year==yr][[f,"net"]].dropna()
        if len(g)<100: line+="   n/a"; continue
        g=g.copy(); g["q"]=pd.qcut(g[f].rank(method="first"),5,labels=[1,2,3,4,5])
        t=g.groupby("q",observed=True).net.mean()*100
        line+=" | %+.2f %+.2f %+.2f %+.2f %+.2f"%(t[1],t[2],t[3],t[4],t[5])
    print(line)
print("\nlegend: 2025 Q1..Q5 | 2026 Q1..Q5")
