import glob, json, os, zipfile, pandas as pd, numpy as np
base="/mnt/d/crypto-data/bt_fx200"
rows=[]
for seg in sorted(os.listdir(base)):
    z=sorted(glob.glob(os.path.join(base,seg,"*.zip")))
    with zipfile.ZipFile(z[-1]) as f:
        d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
    st=list(d["strategy"].values())[0]
    tr=pd.DataFrame(st["trades"]); tr["segment"]=seg
    rows.append(tr)
t=pd.concat(rows,ignore_index=True)
t["open_date"]=pd.to_datetime(t["open_date"],utc=True); t["close_date"]=pd.to_datetime(t["close_date"],utc=True)
t=t.sort_values("close_date").reset_index(drop=True)
out="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/fixed-stake-20"
os.makedirs(out,exist_ok=True)
cols=["pair","is_short","open_date","close_date","stake_amount","profit_ratio","profit_abs","exit_reason","segment"]
t[cols].to_csv(os.path.join(out,"trades.csv.gz"),index=False,compression="gzip",float_format="%.6f")
eq=1000+t.profit_abs.cumsum()
def dd(e): return float((e/e.cummax()-1).min())
s=0;mx=0
for x in t.profit_ratio.values:
    s=s+1 if x<=0 else 0; mx=max(mx,s)
monthly={}
tt=t.copy(); tt["m"]=tt.close_date.dt.strftime("%Y-%m")
prev=1000.0
for m,sub in tt.groupby("m"):
    end=prev+sub.profit_abs.sum()
    monthly[m]={"trades":int(len(sub)),"profit_usdt":round(float(sub.profit_abs.sum()),2),
                "end_equity":round(float(end),2),"ret_pct":round((end/prev-1)*100,2)}
    prev=end
per_year={}
for y in (2025,2026):
    sub=t[t.close_date.dt.year==y]; e=1000+sub.profit_abs.cumsum()
    per_year[str(y)]={"trades":int(len(sub)),"final":round(float(e.iloc[-1]),2),
        "ret_pct":round(float(e.iloc[-1]/1000-1)*100,2),"max_dd_pct":round(dd(e)*100,2),
        "winrate_pct":round(float((sub.profit_abs>0).mean()*100),2),
        "avg_profit_ratio_pct":round(float(sub.profit_ratio.mean()*100),3),
        "min_equity":round(float(e.min()),2)}
ex=t.groupby("exit_reason").agg(n=("profit_abs","size"),sum=("profit_abs","sum"),avg=("profit_ratio","mean")).round(4)
summary={"strategy":"E0V1E64_V26_FIXED200","period":"2025-01-01..2026-11-30",
 "start_equity":1000,"fixed_stake":200,"stake_cap_ratio":0.6,
 "pair_pool":"monthly top-200 by OKX quote volume, refreshed each month",
 "trades":int(len(t)),"final_equity":round(float(eq.iloc[-1]),2),
 "ret_pct":round(float(eq.iloc[-1]/1000-1)*100,2),"max_dd_pct":round(dd(eq)*100,2),
 "min_equity":round(float(eq.min()),2),"max_consecutive_losses":int(mx),
 "winrate_pct":round(float((t.profit_abs>0).mean()*100),2),
 "avg_profit_ratio_pct":round(float(t.profit_ratio.mean()*100),3),
 "avg_stake":round(float(t.stake_amount.mean()),2),
 "years":per_year,"monthly":monthly,
 "exit_reasons":{k:{"n":int(v["n"]),"sum_usdt":round(float(v["sum"]),2),"avg_pct":round(float(v["avg"])*100,3)} for k,v in ex.iterrows()}}
json.dump(summary,open(os.path.join(out,"summary.json"),"w"),indent=1,ensure_ascii=False)
print(json.dumps({k:summary[k] for k in ["trades","final_equity","ret_pct","max_dd_pct","min_equity","max_consecutive_losses","avg_stake"]},indent=1))
print("size cs gz:",os.path.getsize(os.path.join(out,"trades.csv.gz")))
