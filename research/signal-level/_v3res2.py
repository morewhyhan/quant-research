import zipfile,json,glob,os
import numpy as np,pandas as pd
def load(d):
    z=sorted(glob.glob(d+"/backtest-result-*.zip"),key=os.path.getmtime)[-1]
    f=zipfile.ZipFile(z); d0=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d0)); t["od"]=pd.to_datetime(t.open_date); t["cd"]=pd.to_datetime(t.close_date)
    return z,t,d0
for d in ["/mnt/d/crypto-data/bt_v3_2025","/mnt/d/crypto-data/bt_v3_2026"]:
    z,t,d0=load(d)
    print("="*70); print(os.path.basename(z))
    st=d0.get('strategy',{})
    k=list(st.keys())[0] if st else ''
    m=st.get(k,{})
    print("笔数 %d 总盈亏 %.1f 终值 %.1f 每笔 %.3f%% 胜率 %.1f%% PF %.3f"%(
        len(t),t.profit_abs.sum(),1000+t.profit_abs.sum(),t.profit_ratio.mean()*100,(t.profit_ratio>0).mean()*100,
        t.loc[t.profit_abs>0,'profit_abs'].sum()/abs(t.loc[t.profit_abs<0,'profit_abs'].sum())))
    if m: print("ft报告: 收益 %.1f%% 回撤 %.1f%% 笔数 %s"%(m.get('total_profit_percentage',float('nan'))*100 if m.get('total_profit_percentage') else float('nan'), (m.get('max_drawdown_account') or 0)*100, m.get('total_trades')))
    g=t.groupby(t.cd.dt.to_period("M")); eq=1000.0
    for mo,gg in g:
        r=gg.profit_abs.sum()/eq; print("   %s n=%3d pnl=%8.1f ret=%6.1f%%  eq=%7.1f"%(mo,len(gg),gg.profit_abs.sum(),r*100,eq+gg.profit_abs.sum())); eq+=gg.profit_abs.sum()
    e=np.r_[1000,1000+t.sort_values("cd").profit_abs.cumsum().values]
    pk=np.maximum.accumulate(e); print("最大回撤(平仓口径) %.1f%%"%((1-e/pk).max()*100))
    print(" 出场:",t.exit_reason.value_counts().head(6).to_dict())
