
import glob,os,json
import pandas as pd, numpy as np
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_union/futures"
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/month_pools.json"
months=pd.date_range("2026-01-01","2026-11-01",freq="MS",tz="UTC")
qv={}; span={}
for f in sorted(glob.glob(f"{D}/*5m-futures.feather")):
    c=os.path.basename(f).replace("-5m-futures.feather","")
    x=pd.read_feather(f,columns=["date","close","volume"])
    qv[c]=pd.Series((x.close.astype("float64")*x.volume.astype("float64")).values,index=pd.DatetimeIndex(x.date))
    span[c]=(x.date.min(),x.date.max())
print("coins",len(qv))
pools={}
for m in months:
    key=m.strftime("%Y%m")
    w0=m-pd.Timedelta(days=30); w1=m
    rows=[]
    for c,s in qv.items():
        a,b=span[c]
        # 该币在本月必须有数据（否则无法交易）
        has_month = (a < m+pd.Timedelta(days=28)) and (b >= m)
        if not has_month: continue
        v=s[(s.index>=w0)&(s.index<w1)].sum()
        if v>0: rows.append((c,v))
    rows.sort(key=lambda t:-t[1])
    top=[c for c,_ in rows[:200]]
    pools[key]=top
    lb = "前30天" if any(s[(s.index>=w0)&(s.index<w1)].sum()>0 for s in [qv[top[0]]]) else "缺回报窗口"
    print(key,"候选",len(rows),"取",len(top),"第200名成交额%.0f万"% (rows[199][1]/1e4 if len(rows)>199 else 0), "榜首",top[0], flush=True)
json.dump(pools,open(OUT,"w"),indent=1)
# 月度换手率
ks=sorted(pools)
for i in range(1,len(ks)):
    a,b=set(pools[ks[i-1]]),set(pools[ks[i]])
    print(ks[i],"新进",len(b-a),"移出",len(a-b))
