import pandas as pd
f = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_live_replica/futures/BTC_USDT_USDT-5m-futures.feather"
df = pd.read_feather(f).sort_values("date")
print("rows %d  %s -> %s" % (len(df), df.date.min(), df.date.max()))
print(df.head(2).to_string())
print(df.tail(2).to_string())
s = df.set_index("date")["close"]
r = (s.pct_change(288) * 100)
w = r[(r.index >= "2026-11-14 13:00") & (r.index <= "2026-11-24")]
print("\nBTC ret24 in live window: min %.2f p10 %.2f med %.2f p90 %.2f max %.2f" % (w.min(), w.quantile(.1), w.median(), w.quantile(.9), w.max()))
print("share < -3.03%%: %.1f%%   share in [-3.03,1.54]: %.1f%%   share > 1.54%%: %.1f%%" % ((w < -3.03).mean() * 100, ((w >= -3.03) & (w <= 1.54)).mean() * 100, (w > 1.54).mean() * 100))
print("BTC close 11-14 13:00 %.1f   11-24 00:00 %.1f" % (s.asof(pd.Timestamp("2026-11-14 13:00")), s.asof(pd.Timestamp("2026-11-24 00:00"))))
for ts in ["2026-11-15 00:00", "2026-11-18 00:00", "2026-11-22 00:00"]:
    print(ts, "ret24 %.2f%%" % r.asof(pd.Timestamp(ts)))
