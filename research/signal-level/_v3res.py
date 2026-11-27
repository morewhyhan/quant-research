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
    return z,t,d0['strategy'] if 'strategy' in d0 else {}
for d in ["/mnt/d/crypto-data/bt_v3_2025","/mnt/d/crypto-data/bt_v3_2026"]:
    z,t,meta=load(d)
    st=meta.get('E0V1E_v3',{}) if isinstance(meta,dict) else {}
    print("="*70); print(os.path.basename(z))
    print("笔数 %d  总盈亏 %.1f  每笔均值 %.3f%%  胜率 %.1f%%"%(len(t),t.profit_abs.sum(),t.profit_ratio.mean()*100,(t.profit_ratio>0).mean()*100))
    print("终值 %.1f"%(1000+t.profit_abs.sum()))
    # monthly by close
    g=t.groupby(t.cd.dt.to_period("M"))
    eq=1000.0; rows=[]
    for m,gg in g:
        r=gg.profit_abs.sum()/eq; rows.append((str(m),len(gg),round(gg.profit_abs.sum(),1),round(r*100,1))); eq+=gg.profit_abs.sum()
    for r in rows: print("  ",r)
    # dd on close-date equity
    e=1000+t.sort_values("cd").profit_abs.cumsum().values
    pk=np.maximum.accumulate(np.r_[1000,e]); dd=(1-e/pk).max()
    print("最大回撤(按平仓) %.1f%%"%(dd*100))
    print(t.exit_reason.value_counts().head(8).to_dict())
