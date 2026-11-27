import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True).sort_values("close_date").reset_index(drop=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(pr)
rng=np.random.default_rng(3); B=2000; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
def run(seq,k,hc):
    eq=1000.0; base=k*1000.0; mn=1e9
    for j in seq:
        s=min(base*mu[j], eq*0.99, eq*0.60); eq+=s*(pr[j]-hc); mn=min(mn,eq)
    return mn/(k*1000)
print("实盘执行劣化 0.35pp/笔（对应 REPLICA→CLOSEONLY198 实测差距）")
print(f"{'固定额':>6}{'终值中位':>9}{'回撤中位':>9}{'跌破1.0概率':>10}{'跌破1.5概率':>10}{'亏钱概率':>8}")
for k in [0.2,0.3,0.4,0.5]:
    a=[]
    for b in range(B):
        eq=1000.0; base=k*1000.0; mn=1e9; peak=1000.0; mdd=0
        for j in idx[b]:
            s=min(base*mu[j], eq*0.99, eq*0.60); eq+=s*(pr[j]-0.0035); mn=min(mn,eq)
            peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
        a.append((eq,mdd,mn/(k*1000)))
    a=np.array(a)
    print(f"{k*100:5.0f}%{np.median(a[:,0]):9.0f}{np.median(a[:,1])*100:8.1f}%{(a[:,2]<1.0).mean():10.1%}{(a[:,2]<1.5).mean():10.1%}{(a[:,0]<1000).mean():8.1%}")
