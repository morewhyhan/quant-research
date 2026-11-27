import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float)
y=t.year if "year" in t else None
n25=len(pd.read_pickle("/tmp/pp_2025.pkl"))
def run(seq,k,eq0=1000.0):
    eq=eq0; base=k*1000.0; out=np.empty(len(seq))
    for i,j in enumerate(seq):
        stake=min(base*mu[j], eq*0.99)
        eq+=stake*pr[j]; out[i]=eq
    return out
def mdd(e):
    return (e/np.maximum.accumulate(e)-1).min()
print("固定金额（初始 1000 的 k%%）——每年各自 1000 起")
print(f"{'k':>5}{'2025终值':>10}{'2025回撤':>10}{'2026终值':>10}{'2026回撤':>10}{'两年终值':>10}{'两年回撤':>10}")
for k in [0.05,0.08,0.10,0.12,0.15,0.20,0.25,0.30,0.40]:
    e25=run(np.arange(n25),k); e26=run(np.arange(n25,len(t)),k)
    e2=run(np.arange(len(t)),k)
    print(f"{k*100:5.0f}{e25[-1]:10.0f}{mdd(e25):10.1%}{e26[-1]:10.0f}{mdd(e26):10.1%}{e2[-1]:10.0f}{mdd(e2):10.1%}")
rng=np.random.default_rng(5); B=800; n=len(t); L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print()
print("抽样 800 条两年路径")
print(f"{'k':>5}{'终值中位':>10}{'p10':>8}{'亏损概率':>9}{'回撤中位':>9}{'P(>20)':>8}{'P(>30)':>8}{'P(>50)':>8}")
for k in [0.05,0.08,0.10,0.12,0.15,0.20,0.25,0.30,0.40]:
    fins=[];dds=[]
    for b in range(B):
        e=run(idx[b],k); dds.append(mdd(e)); fins.append(e[-1])
    dds=np.array(dds); fins=np.array(fins)
    print(f"{k*100:5.0f}{np.median(fins):10.0f}{np.percentile(fins,10):8.0f}{(fins<1000).mean():9.1%}{np.median(dds):9.1%}{(dds<=-0.20).mean():8.1%}{(dds<=-0.30).mean():8.1%}{(dds<=-0.50).mean():8.1%}")
