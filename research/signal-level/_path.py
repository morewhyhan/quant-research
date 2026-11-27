import json, zipfile, glob, os, pandas as pd
live = pd.read_csv("/tmp/live_trades.csv")
live["close_ts"] = pd.to_datetime(live.close_date)
live = live.sort_values("close_ts")
eq = 288.74 + live.close_profit_abs.cumsum()
print("LIVE start 288.74  end %.2f  ret %.2f pct" % (eq.iloc[-1], eq.iloc[-1]/288.74*100-100))
print("  min %.2f (%s)  max %.2f" % (eq.min(), live.close_ts.iloc[eq.values.argmin()], eq.max()))
dd = (eq.cummax()-eq)/eq.cummax()
print("  maxDD %.2f pct at %s" % (dd.max()*100, live.close_ts.iloc[dd.values.argmax()]))
print("  n=%d  win=%d  avg win %.2f pct  avg loss %.2f pct" % (len(live),(live.close_profit>0).sum(),
      live[live.close_profit>0].close_profit.mean()*100, live[live.close_profit<=0].close_profit.mean()*100))

for d in ["/mnt/d/crypto-data/bt_rep2"]:
    z = zipfile.ZipFile(sorted(glob.glob(d+"/*.zip"), key=os.path.getmtime)[-1])
    n = [x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
    S = json.loads(z.read(n))["strategy"]; S = S[list(S.keys())[0]]
    t = pd.DataFrame(S["trades"]).sort_values("close_timestamp")
    t["ts"] = pd.to_datetime(t.close_timestamp, unit="ms", utc=True)
    e = 1000*(1+t.profit_ratio).cumprod()
    print("\nBT  start 1000  end %.2f  ret %.2f pct" % (e.iloc[-1], e.iloc[-1]/1000*100-100))
    print("  min %.2f (%s)  max %.2f" % (e.min(), t.ts.iloc[e.values.argmin()].date(), e.max()))
    dd2 = (e.cummax()-e)/e.cummax()
    print("  maxDD %.2f pct at %s" % (dd2.max()*100, t.ts.iloc[dd2.values.argmax()].date()))
    print("  n=%d  win=%d  avg win %.2f pct  avg loss %.2f pct" % (len(t),(t.profit_ratio>0).sum(),
          t[t.profit_ratio>0].profit_ratio.mean()*100, t[t.profit_ratio<=0].profit_ratio.mean()*100))
    print("  first %s last %s" % (t.ts.iloc[0], t.ts.iloc[-1]))
