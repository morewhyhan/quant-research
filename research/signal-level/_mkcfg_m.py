import pandas as pd, glob, os, json, copy
ARCH="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
UNION="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
# ---- 2026 M01 dir
out26="/mnt/d/crypto-data/union_m/M01/futures"; os.makedirs(out26,exist_ok=True)
if len(glob.glob(out26+"/*.feather"))<10:
    for f in glob.glob(UNION+"/*-5m-futures.feather"):
        b=os.path.basename(f)
        df=pd.read_feather(f); df["date"]=pd.to_datetime(df.date,utc=True).dt.tz_localize(None)
        sub=df[(df.date>=pd.Timestamp("2024-12-25"))&(df.date<pd.Timestamp("2026-02-03"))]
        if len(sub)<500: continue
        sub.reset_index(drop=True).to_feather(os.path.join(out26,b))
print("M01_2026 files",len(glob.glob(out26+"/*.feather")))
# ---- 2025 monthly pools ordered by previous-month volume
mon={}
for f in glob.glob(ARCH+"/*-5m-futures.feather"):
    b=os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","")
    df=pd.read_feather(f,columns=["date","volume","close"])
    d=pd.to_datetime(df.date,utc=True).dt.tz_localize(None)
    q=pd.Series((df.volume*df.close).values,index=d.dt.to_period("M")).groupby(level=0).sum()
    mon[b]=q
V=pd.DataFrame(mon).T
cols=list(V.columns)
pools25={}
for i in range(1,13):
    cur=pd.Period(f"2025-{i:02d}","M"); prev=cur-1
    s=V[prev].dropna().sort_values(ascending=False) if prev in V.columns else V[cur].dropna().sort_values(ascending=False)
    pools25[f"M{i:02d}"]=list(s.index[:200])
json.dump(pools25,open("/mnt/d/crypto-data/mpool25.json","w"))
print({k:len(v) for k,v in list(pools25.items())[:3]}, pools25["M12"][:5])
# ---- configs
tpl=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3_2026_nolook.json"))
def mk(pairs,path):
    c=copy.deepcopy(tpl); c["exchange"]["pair_whitelist"]=[p.replace("_","/",1)+":USDT" if "_" in p else p+"/USDT:USDT" for p in pairs]
    json.dump(c,open(path,"w"),indent=1)
def fmt(ps):
    return [p.replace("_","/",1)+":USDT" for p in ps]
cfgdir="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
made=[]
for k,v in pools25.items():
    d=f"/mnt/d/crypto-data/v3m25/{k}/futures"
    have={os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","") for f in glob.glob(d+"/*.feather")}
    ps=[p for p in v if p in have]
    c=copy.deepcopy(tpl); c["exchange"]["pair_whitelist"]=fmt(ps)
    p=os.path.join(cfgdir,f"cfg_v3m25_{k}.json"); json.dump(c,open(p,"w"),indent=1); made.append((k,len(ps)))
print("2025 cfgs",made)
mp=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/month_pools.json"))
made26=[]
for k,v in sorted(mp.items()):
    d=f"/mnt/d/crypto-data/union_m/M{k[4:6]}/futures"
    have={os.path.basename(f).replace("-5m-futures.feather","").replace("_USDT_USDT","") for f in glob.glob(d+"/*.feather")}
    ps=[p for p in v if p.replace("_USDT_USDT","") in have]
    c=copy.deepcopy(tpl); c["exchange"]["pair_whitelist"]=fmt(ps)
    p=os.path.join(cfgdir,f"cfg_v3m26_M{k[4:6]}.json"); json.dump(c,open(p,"w"),indent=1); made26.append((k,len(ps)))
print("2026 cfgs",made26)