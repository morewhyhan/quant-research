import glob, pandas as pd, os
d="/freqtrade/user_data/data/okx/futures"
files=sorted(glob.glob(d+"/*-1d-futures.feather"))
print("1d files:", len(files))
rows=[]
for f in files[:1000]:
    sym=os.path.basename(f).replace("-1d-futures.feather","")
    try:
        df=pd.read_feather(f)
    except Exception:
        continue
    if df.empty: continue
    df=df.sort_values("date").tail(30)
    qv=(df["volume"]*df["close"]).sum()
    rows.append((sym.split("_")[0], qv, df["volume"].sum(), df["close"].iloc[-1]))
rows.sort(key=lambda r:-r[1])
print("top by volume*close:")
for r in rows[:12]: print("  %-10s qv=%.3e vol=%.3e px=%.6g"%r)
print("ETH/BTC/PEPE:")
for r in rows:
    if r[0] in ("ETH","BTC","PEPE","SHIB","BONK","DOGE"): print("  %-10s qv=%.3e vol=%.3e px=%.6g"%r)
