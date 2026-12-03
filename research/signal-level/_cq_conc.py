import pandas as pd, numpy as np
s=[]
for fn in ["path_okx_2025_sig","path_okx_2026_sig"]:
    d=pd.read_feather(f"/mnt/d/crypto-data/sigval/{fn}.ft"); d["entry_time"]=pd.to_datetime(d.entry_time,utc=True); s.append(d)
s=pd.concat(s,ignore_index=True); s["coin"]=s.pair.str.replace("/USDT:USDT","",regex=False); s["year"]=s.entry_time.dt.year
for yr in (2025,2026):
    g=s[s.year==yr]
    c=g.groupby("coin").agg(n=("net","size"),tot=("net","sum"),ev=("net","mean"))
    pos=(c.tot>0).mean()*100
    c=c.sort_values("tot",ascending=False)
    top10=c.head(10).tot.sum()/c.tot.sum()*100
    print("%d: coins %d, 盈利币占比 %.1f%%, 中位笔数 %d, 前10币贡献 %.0f%%, 全部 %+.0f"%(yr,len(c),pos,int(c.n.median()),top10,g.net.sum()))
    print("   top5:", ", ".join(f"{i} {r.tot:+.0f}({int(r.n)})" for i,r in c.head(5).iterrows()))
    print("   worst:", ", ".join(f"{i} {r.tot:+.0f}({int(r.n)})" for i,r in c.tail(3).iterrows()))
