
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
for k,root in (("20%","/mnt/d/crypto-data/bt_q_f20"),("40%","/mnt/d/crypto-data/bt_q_f40")):
    t=load(sorted(glob.glob(root+"/Q1/*.zip"))[-1])
    eq=1000+np.concatenate([[0],np.cumsum(t.profit_abs.values)[:-1]])
    expo=t.stake_amount.values/eq
    print(k,"n",len(t),"profit %.1f"%t.profit_abs.sum(),"per-trade %.3f%%"%(t.profit_ratio.mean()*100),
          "stake mean %.0f"%t.stake_amount.mean(),"expo mean %.1f%% med %.1f%% max %.1f%%"%(expo.mean()*100,np.median(expo)*100,expo.max()*100))
