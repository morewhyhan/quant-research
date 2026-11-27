import glob,os,json,pandas as pd
B="/mnt/c/Users/why/Desktop/ft_userdata"
def vols(d):
    out={}
    for f in glob.glob(f"{B}/user_data/data/{d}/futures/*-5m-futures.feather"):
        n=os.path.basename(f).replace("-5m-futures.feather","")
        base=n.split("_")[0]
        pair=f"{base}/USDT:USDT"
        try:
            x=pd.read_feather(f,columns=["close","volume"])
        except Exception: continue
        if not len(x): continue
        out[pair]=float((x.close*x.volume).sum())
    return out
v24=vols("okx_2024"); v25=vols("okx_2025_full_server_archive")
print("2024池",len(v24),"2025池",len(v25))
top24=sorted(v24,key=v24.get,reverse=True)
top25=sorted(v25,key=v25.get,reverse=True)
avail25=set(v25)
w25=[p for p in top24 if p in avail25][:200]
print("2025 用 2024 排名可用", len(w25), " 前5:", [(p,f"{v24[p]/1e9:.1f}B") for p in top24[:5]])
# 2026 覆盖检查
def cov(p):
    b=p.split("/")[0]
    for d in ["okx_2026_full","okx_2026_tail","okx_2026_combined"]:
        f=f"{B}/user_data/data/{d}/futures/{b}_USDT_USDT-5m-futures.feather"
        if os.path.exists(f) and os.path.getsize(f)>10000:
            try:
                x=pd.read_feather(f,columns=["date"])
            except Exception: continue
            if len(x) and x.date.max()>=pd.Timestamp("2026-11-15",tz="UTC"):
                return d, x.date.min(), len(x)
    return None,None,0
w26=top25[:200]
miss=[]
for p in w26:
    d,a,n=cov(p)
    if d is None: miss.append(p)
print("2026 池",len(w26),"已有全年数据",len(w26)-len(miss),"缺",len(miss))
print("缺:",",".join(p.split('/')[0] for p in miss))
json.dump({"w25":w25,"w26":w26,"v24":v24,"v25":v25,"miss26":miss},open("/mnt/d/crypto-data/pools.json","w"))
