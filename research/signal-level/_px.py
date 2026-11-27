import pandas as pd
base = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_live_replica/futures/"
checks = [("PIEVERSE_USDT_USDT", "2026-11-22 12:05", 4.1336, 3.378, "2026-11-22 12:35"),
          ("NES_USDT_USDT", "2026-11-23 23:30", None, None, None),
          ("AKE_USDT_USDT", "2026-11-15 14:35", None, None, None)]
for sym, t0, p0, p1, t1 in checks:
    df = pd.read_feather(base + sym + "-5m-futures.feather").sort_values("date").set_index("date")
    print("%-14s rows %5d  %s -> %s" % (sym, len(df), df.index.min(), df.index.max()))
    ts = pd.Timestamp(t0, tz="UTC")
    print("   close @ %s = %s" % (t0, df.close.asof(ts)))
    if p0:
        print("   live entry %.4f   live exit %.4f @ %s ; local close there = %s" % (p0, p1, t1, df.close.asof(pd.Timestamp(t1, tz="UTC"))))
    g = df.index.to_series().diff().dt.total_seconds().div(300)
    print("   gaps >1x5m: %d   max gap steps %.0f   dup timestamps %d" % ((g > 1.5).sum(), g.max(), df.index.duplicated().sum()))
