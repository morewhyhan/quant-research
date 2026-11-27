import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(t)
def run(seq,k,cap=0.60,guard=3.0):
    eq=1000.0; base=k*1000.0; out=np.empty(len(seq)); hits=0; dead=False
    for i,j in enumerate(seq):
        if eq < base*guard: hits+=1
        s=min(base*mu[j], eq*0.99, eq*cap)
        eq+=s*pr[j]; out[i]=eq
        if eq<=0: dead=True
    return out,hits,dead
def mdd(e): e=np.asarray(e,float); return (e/np.maximum.accumulate(e)-1).min()
ks=[0.20,0.30,0.40,0.50,0.60,0.70,0.80]
print("同一批 2,305 笔（2025+2026 每月重排池），单笔上限 60% 权益")
print(f"{'固定额':>6}{'终值':>8}{'收益':>9}{'最大回撤':>9}{'最低权益':>9}{'最低/固定额':>11}{'触发次数':>7}{'归零':>5}")
for k in ks:
    e,h,d=run(np.arange(n),k)
    print(f"{k*100:5.0f}%{e[-1]:8.0f}{(e[-1]/1000-1)*100:8.0f}%{mdd(e)*100:8.1f}%{e.min():9.0f}{e.min()/(k*1000):11.2f}{h:7d}{str(d):>5}")
rng=np.random.default_rng(11); B=600; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
print("\n抽样 600 条两年路径")
print(f"{'固定额':>6}{'终值中位':>10}{'p5':>8}{'亏钱':>7}{'回撤中位':>9}{'P(>30)':>8}{'P(>50)':>8}{'P(权益<固定额)':>13}{'最低权益中位':>9}")
for k in ks:
    f=[];d=[];mn=[];st=0
    for b in range(B):
        e,_,_=run(idx[b],k); f.append(e[-1]); d.append(mdd(e)); mn.append(e.min())
        if e.min()<k*1000: st+=1
    f=np.array(f); d=np.array(d)
    print(f"{k*100:5.0f}%{np.median(f):10.0f}{np.percentile(f,5):8.0f}{(f<1000).mean():7.1%}{np.median(d)*100:8.1f}%{(d<=-0.30).mean():8.1%}{(d<=-0.50).mean():8.1%}{st/B:13.1%}{np.median(mn):9.0f}")
