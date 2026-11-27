
import zipfile,json,glob,numpy as np,pandas as pd
def load(z):
    f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d)); t["close_date"]=pd.to_datetime(t["close_date"],utc=True,format="mixed")
    return t.sort_values("close_date")
for k,root in (("20%","/mnt/d/crypto-data/bt_q_f20"),("40%","/mnt/d/crypto-data/bt_q_f40")):
    print("==",k)
    for q in ["Q1","Q2","Q3","Q4"]:
        t=load(sorted(glob.glob(f"{root}/{q}/*.zip"))[-1])
        print(f"  {q} n={len(t):4d} profit={t.profit_abs.sum():8.1f} per={t.profit_ratio.mean()*100:+.3f}% win={(t.profit_ratio>0).mean()*100:.0f}% "
              f"worst={t.profit_ratio.min()*100:.1f}% nlong={(t.is_short==0).sum()} nshort={(t.is_short==1).sum()}")
    t=load(sorted(glob.glob(f"{root}/Q1/*.zip"))[-1])
    print("  Q1 exits:", t.exit_reason.value_counts().head(4).to_dict())
    print("  Q1 top5 loss:", t.nsmallest(5,"profit_ratio")[["pair","profit_ratio","exit_reason"]].values.tolist())
