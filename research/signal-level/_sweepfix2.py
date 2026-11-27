import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(t)
def run(seq,k,cap=0.60,guard=1.5):
    eq=1000.0; base=k*1000.0; out=np.empty(len(seq)); lock=0
    for i,j in enumerate(seq):
        s=min(base*mu[j], eq*0.99, eq*cap)
        if eq < base*guard: lock+=1; s=0.0
        eq+=s*pr[j]; out[i]=eq
    return out,lock
def mdd(e): e=np.asarray(e,float); return (e/np.maximum.accumulate(e)-1).min()
rng=np.random.default_rng(11); B=600; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print("guard=权益<1.5×固定额 就停手（不再补足）")
print(f"{'固定额':>6}{'终值':>8}{'最大回撤':>9}{'停手次数':>7} |{'抽样终值中位':>10}{'回撤中位':>9}{'P(>30)':>8}{'P(>50)':>8}")
for k in [0.20,0.30,0.40,0.50,0.60]:
    e,lock=run(np.arange(n),k)
    f=[];d=[]
    for b in range(B):
        x,_=run(idx[b],k); f.append(x[-1]); d.append(mdd(x))
    d=np.array(d)
    print(f"{k*100:5.0f}%{e[-1]:8.0f}{mdd(e)*100:8.1f}%{lock:7d} |{np.median(f):10.0f}{np.median(d)*100:8.1f}%{(d<=-0.30).mean():8.1%}{(d<=-0.50).mean():8.1%}")
