import pandas as pd, numpy as np
t=pd.concat([pd.read_pickle("/tmp/pp_2025.pkl"),pd.read_pickle("/tmp/pp_2026.pkl")],ignore_index=True).sort_values("close_date").reset_index(drop=True)
pr=t.profit_ratio.values.astype(float); mu=t.mult.values.astype(float); n=len(pr)
def streak(r):
    s=0;mx=0
    for x in r:
        s=s+1 if x<=0 else 0; mx=max(mx,s)
    return mx
print("原始：最长连亏 %d 笔；亏损单均值 %.2f%%；亏损单 p5 %.1f%%；盈利单均值 %.2f%%"%(streak(pr),pr[pr<0].mean()*100,np.percentile(pr,5)*100,pr[pr>0].mean()*100))
rng=np.random.default_rng(3); B=5000; L=20; nb=int(np.ceil(n/L))
starts=rng.integers(0,n,size=(B,nb)); idx=((starts[:,:,None]+np.arange(L)[None,None,:]).reshape(B,nb*L)%n)[:,:n]
def run(seq,k,haircut):
    eq=1000.0; base=k*1000.0; mn=1e9
    for j in seq:
        s=min(base*mu[j], eq*0.99, eq*0.60)
        eq+=s*(pr[j]-haircut); mn=min(mn,eq)
        if eq<=0: return eq,mn
    return eq,mn
for hc,lab in [(0.0,"原始"),(0.0015,"每笔再扣 0.15pp（模拟实盘执行劣化）")]:
    st=[];dd_unit=[];res={k:[] for k in [0.2,0.3,0.4,0.5,0.6,0.8]}
    for b in range(B):
        sq=idx[b]; st.append(streak(pr[sq]))
        for k in res: res[k].append(run(sq,k,hc)[1]/(k*1000))
    st=np.array(st)
    print("\n== %s =="%lab)
    print("最长连亏：中位 %d，90分位 %d，99分位 %d，最坏 %d"%(np.median(st),np.percentile(st,90),np.percentile(st,99),st.max()))
    print(f"{'固定额':>6}{'最低权益/固定额 中位':>16}{'p5':>8}{'p1':>8}{'跌破1.0概率':>10}{'跌破1.5概率':>10}")
    for k in res:
        a=np.array(res[k])
        print(f"{k*100:5.0f}%{np.median(a):16.2f}{np.percentile(a,5):8.2f}{np.percentile(a,1):8.2f}{(a<1.0).mean():10.1%}{(a<1.5).mean():10.1%}")
