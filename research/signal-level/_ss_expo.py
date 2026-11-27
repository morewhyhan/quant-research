
import zipfile,json,glob,numpy as np,pandas as pd
z=sorted(glob.glob("/mnt/d/crypto-data/bt_fin_2025-*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
def ft(o):
    if isinstance(o,dict):
        if "trades" in o and isinstance(o["trades"],list): return o["trades"]
        for v in o.values():
            x=ft(v)
            if x: return x
    return None
t=pd.DataFrame(ft(d)).sort_values("close_date").reset_index(drop=True)
eq=1000.0; expo=[]; rr=[]
for _,r in t.iterrows():
    expo.append(r.stake_amount/eq); rr.append(r.profit_ratio); eq+=r.stake_amount*r.profit_ratio
expo=np.array(expo); rr=np.array(rr)
# 只看稳态：权益 > 2500(=2.5x floor) 之后的仓位
eq=1000.0; ss=[]
for i,r in t.iterrows():
    if eq>2500: ss.append(expo[i])
    eq+=r.stake_amount*r.profit_ratio
print("稳态样本",len(ss),"平均实际仓位 %.1f%%  中位 %.1f%%"%(np.mean(ss)*100,np.median(ss)*100))
print("名义40%% 倍数均值 %.2f"%(np.mean(ss)/0.4))
