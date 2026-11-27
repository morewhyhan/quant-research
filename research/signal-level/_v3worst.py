import zipfile,json,glob,os
import pandas as pd
def load(d):
    z=sorted(glob.glob(d+"/backtest-result-*.zip"),key=os.path.getmtime)[-1]
    f=zipfile.ZipFile(z); d0=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    def ft(o):
        if isinstance(o,dict):
            if "trades" in o and isinstance(o["trades"],list): return o["trades"]
            for v in o.values():
                x=ft(v)
                if x: return x
    t=pd.DataFrame(ft(d0)); t["cd"]=pd.to_datetime(t.close_date); return t
t=load("/mnt/d/crypto-data/bt_v3_2026")
t["m"]=t.cd.dt.to_period("M")
mar=t[t.m.astype(str)=="2026-03"].sort_values("profit_abs")
print("2026-03 最差 6 笔")
print(mar[["pair","is_short","profit_ratio","profit_abs","stake_amount","exit_reason","open_date","close_date"]].head(6).to_string(index=False))
print()
print("2026 全年最差 8 笔")
print(t.sort_values("profit_abs")[["pair","is_short","profit_ratio","profit_abs","exit_reason","open_date"]].head(8).to_string(index=False))
print()
print("方向: 空 %d 笔 合计 %.0f / 多 %d 笔 合计 %.0f"%(len(t[t.is_short==1]),t[t.is_short==1].profit_abs.sum(),len(t[t.is_short==0]),t[t.is_short==0].profit_abs.sum()))
print("亏损超 15%% 的笔数:",len(t[t.profit_ratio<-0.15]))
print(t.exit_reason.value_counts().to_dict())
