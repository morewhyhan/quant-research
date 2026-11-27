
import zipfile,json,glob
import numpy as np,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
def prep(z,f_nom,start=1000.0,floor=1000.0):
    t=load(z).sort_values("close_date").reset_index(drop=True)
    eq=start+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    mult=(t.stake_amount.values/eq)/f_nom
    keep=eq>floor/f_nom*1.05
    return t.profit_ratio.values[keep],mult[keep],eq[keep]

sets={}
r,m,_=prep("/mnt/d/crypto-data/bt_prior_2025/backtest-result-2026-11-27_07-08-37.zip",0.40)
sets["2025清洁池"]=(r,m)
r2,m2,_=prep("/mnt/d/crypto-data/bt_fin_2025-2026-11-19_04-24-59.zip",0.40)
sets["2025前视池"]=(r2,m2)
T=pd.read_feather("/mnt/d/crypto-data/bt_month/dyn_trades.feather")
sets["2026动态池"]=(T.profit_ratio.values,T["mult"].values)
for k,(a,b) in sets.items():
    print(k,"n",len(a),"均值 %.3f%% 标准差 %.2f%% 中位 %.3f%%  倍数均值 %.2f 中位 %.2f"%(a.mean()*100,a.std()*100,np.median(a)*100,b.mean(),np.median(b)))

def g(f,r,m,cap=0.60):
    e=np.minimum(f*m,cap)
    return np.mean(np.log1p(e*r))
grid=np.arange(0.0,1.01,0.01)
print("\n最优点（对数增长率最大化，含 60% 上限）")
for k in sets:
    r,m=sets[k]
    gs=np.array([g(f,r,m) for f in grid]); i=gs.argmax()
    # 半凯利：f/2 的增长率相对于最优点
    print("%-10s f*=%.2f  g=%.4f   f*/2 时 g=%.4f   f=0.20 时 g=%.4f   f=0.40 时 g=%.4f"%(k,grid[i],gs[i],g(grid[i]/2,r,m),g(0.20,r,m),g(0.40,r,m)))
# 合并
r=np.concatenate([sets["2025清洁池"][0],sets["2026动态池"][0]]); m=np.concatenate([sets["2025清洁池"][1],sets["2026动态池"][1]])
gs=np.array([g(f,r,m) for f in grid]); i=gs.argmax()
print("合并(2025清洁+2026动态) f*=%.2f g=%.4f"%(grid[i],gs[i]))
# 自助：每批 60 笔的 f*
rng=np.random.default_rng(0)
for k in ("2025清洁池","2026动态池"):
    r,m=sets[k]; N=len(r); fstar=[]
    for _ in range(2000):
        idx=rng.integers(0,N,N)
        gg=np.array([g(f,r[idx],m[idx]) for f in grid])
        fstar.append(grid[gg.argmax()])
    fs=np.array(fstar)
    print(k,"f* 自助 中位 %.2f  p10 %.2f  p90 %.2f  P(f*=0) %.0f%%"%(np.median(fs),np.percentile(fs,10),np.percentile(fs,90),(fs==0).mean()*100))
