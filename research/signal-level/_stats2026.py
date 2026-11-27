import zipfile,pandas as pd,io,glob,json
z=sorted(glob.glob("/mnt/d/crypto-data/bt_scaled_2026/*.zip"))[-1]
f=zipfile.ZipFile(z)
w=[n for n in f.namelist() if "wallet" in n][0]
d=pd.read_feather(io.BytesIO(f.read(w)))
eq=d.set_index(pd.to_datetime(d.date,utc=True))["total_quote"]
m=eq.resample("1ME").last()
m0=pd.concat([eq.resample("1ME").first().shift(1).fillna(eq.iloc[0]),m],axis=1).iloc[:,1]
mr=(m/m.shift(1).fillna(eq.iloc[0])-1)*100
print("月度收益:")
for i,v in mr.items(): print(f"  {i.strftime('%Y-%m')} {v:+7.1f}%   月末 {m[i]:8.1f}")
print(f"\n最好月 {mr.max():+.1f}%  最差月 {mr.min():+.1f}%  正月 {(mr>0).sum()}/{len(mr)}")
tr=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=tr["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
t=pd.DataFrame(st["trades"])
t["open"]=pd.to_datetime(t.open_date,utc=True); t["close"]=pd.to_datetime(t.close_date,utc=True)
print(f"\n笔数 {len(t)}  每笔均 {t.profit_ratio.mean()*100:+.3f}%  胜率 {(t.profit_ratio>0).mean()*100:.1f}%")
print(f"盈 {t.loc[t.profit_ratio>0,'profit_ratio'].mean()*100:+.2f}%  亏 {t.loc[t.profit_ratio<0,'profit_ratio'].mean()*100:+.2f}%")
# 三个最差月份
for i in mr.nsmallest(3).index:
    k=t[(t.close>=i.replace(day=1))&(t.close<i+pd.offsets.MonthEnd(1))]
    print(f"\n{i.strftime('%Y-%m')} {mr[i]:+.1f}%  {len(k)}笔  最差3笔:")
    for _,r in k.nsmallest(3,"profit_ratio").iterrows():
        print(f"   {r['pair']:14s} {r.open.strftime('%m-%d %H:%M')} {r.profit_ratio*100:+6.2f}% {r.exit_reason}")
