
import zipfile,json,glob,numpy as np,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
for q in ["Q1","Q2","Q3","Q4"]:
    t=load(sorted(glob.glob(f"/mnt/d/crypto-data/bt_q_f20/{q}/*.zip"))[-1])
    eqb=1000+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    print(q,"n",len(t),"sum_abs %.1f"%t.profit_abs.sum(),
          "prod(1+ratio)-1 %.4f"%np.prod(1+t.profit_ratio.values).__sub__(1),
          "ratio*stake/eqb sum %.4f"%(t.profit_ratio.values*t.stake_amount.values/eqb).sum(),
          "stake/eqb max %.2f mean %.2f"%( (t.stake_amount.values/eqb).max(), (t.stake_amount.values/eqb).mean()),
          "abs/(stake) vs ratio maxdiff %.5f"%(t.profit_abs.values/t.stake_amount.values - t.profit_ratio.values).__abs__().max())
