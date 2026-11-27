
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
for name,z in (("A 原live策略+live池+okx_2026_full","/mnt/d/crypto-data/bt_iso/live_on_full/*.zip"),
               ("B 原live策略+新池+新数据","/mnt/d/crypto-data/bt_iso/f20_on_pool_q1/*.zip"),
               ("C 新策略F20+新池(Q1)","/mnt/d/crypto-data/bt_q_f20/Q1/*.zip")):
    t=load(sorted(glob.glob(z))[-1])
    print(f"{name}: n={len(t)} profit={t.profit_abs.sum():.1f} per={t.profit_ratio.mean()*100:+.3f}% win={(t.profit_ratio>0).mean()*100:.0f}% stake_mean={t.stake_amount.mean():.0f}")
