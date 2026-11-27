import pandas as pd
live = pd.read_csv("/tmp/live_trades.csv")
live["o"] = pd.to_datetime(live.open_date); live["c"] = pd.to_datetime(live.close_date)
d = (live.c - live.o).dt.total_seconds() / 3600
print("live: n=%d  mean %.2f h  median %.2f h  sum %.0f h" % (len(live), d.mean(), d.median(), d.sum()))
print(d.groupby(live.exit_reason).agg(["size", "mean", "median"]).round(2).to_string())
live["gap_after"] = (live.o.shift(-1) - live.c).dt.total_seconds() / 60
print("\ngap between close and next open (min): median %.1f  p90 %.1f  negative(count overlapping) %d" % (
    live.gap_after.median(), live.gap_after.quantile(.9), (live.gap_after < 0).sum()))
