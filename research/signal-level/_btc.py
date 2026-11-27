import pandas as pd, glob, os
d = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_live_replica"
fs = [f for f in glob.glob(d + "/*BTC*") if "5m" in f and f.endswith(".feather")]
print(fs)
for f in fs:
    df = pd.read_feather(f)
    print(os.path.basename(f), len(df), df.date.min(), df.date.max())
    df = df.sort_values("date")
    r = df.set_index("date")["close"].pct_change(288) * 100
    w = r[(r.index >= "2026-11-13") & (r.index <= "2026-11-24")]
    print("ret24 pct over window: min %.2f  p10 %.2f  median %.2f  p90 %.2f  max %.2f" % (w.min(), w.quantile(.1), w.median(), w.quantile(.9), w.max()))
    print("share < -3.03%%: %.1f%%   share > 1.54%%: %.1f%%   NaN: %d" % ((w < -3.03).mean() * 100, (w > 1.54).mean() * 100, w.isna().sum()))
    print("close at 2026-11-14 / 2026-11-23:", df.set_index("date")["close"].asof(pd.Timestamp("2026-11-14")), df.set_index("date")["close"].asof(pd.Timestamp("2026-11-23")))
