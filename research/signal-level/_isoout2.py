
import zipfile,json,glob,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    return pd.DataFrame(ft(d))
for name,z in (("A live池 + okx_2026_full","/mnt/d/crypto-data/bt_iso/live_on_full/*.zip"),
               ("C live池 + 合并数据","/mnt/d/crypto-data/bt_iso/live_on_pool/*.zip"),
               ("B clean池 + 合并数据","/mnt/d/crypto-data/bt_iso/f20_on_pool_q1/*.zip")):
    t=load(sorted(glob.glob(z))[-1])
    print(f"{name}: n={len(t)} profit={t.profit_abs.sum():.1f} per={t.profit_ratio.mean()*100:+.3f}%")
