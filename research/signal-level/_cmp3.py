import json, zipfile, glob, os, pandas as pd, numpy as np

def load(d):
    zips = sorted(glob.glob(d + "/*.zip"), key=os.path.getmtime)
    z = zipfile.ZipFile(zips[-1])
    name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
    S = json.loads(z.read(name))["strategy"]
    S = S[list(S.keys())[0]]
    df = pd.DataFrame(S["trades"])
    df["open_ts"] = pd.to_datetime(df.open_timestamp, unit="ms", utc=True).dt.tz_localize(None)
    df["close_ts"] = pd.to_datetime(df.close_timestamp, unit="ms", utc=True).dt.tz_localize(None)
    df["k"] = df.pair + "|" + df.open_ts.dt.floor("5min").astype(str)
    return df, S

sig, Ss = load("/mnt/d/crypto-data/bt_replica_signals")
bt1, Sb = load("/mnt/d/crypto-data/bt_replica")
live = pd.read_csv("/tmp/live_trades.csv")
live["open_ts"] = pd.to_datetime(live.open_date)
live["close_ts"] = pd.to_datetime(live.close_date)
live["k"] = live.pair + "|" + live.open_ts.dt.floor("5min").astype(str)

win_lo = live.open_ts.min().floor("5min")
win_hi = live.open_ts.max()
sig_w = sig[(sig.open_ts >= win_lo) & (sig.open_ts <= win_hi)]
print("signals in live window: %d (total %d)" % (len(sig_w), len(sig)))
print("bt 1-slot in window: %d   live: %d" % (len(bt1[bt1.open_ts >= win_lo]), len(live)))
print("signal side split:", sig_w.is_short.value_counts().to_dict())
print("live  side split:", live.is_short.value_counts().to_dict())

live_in_sig = live.k.isin(set(sig_w.k))
print("\nlive trades that exist in signal set: %d/%d" % (live_in_sig.sum(), len(live)))
miss = live[~live_in_sig]
print("live trades NOT in signal set: %d  pnl %.2f" % (len(miss), miss.close_profit_abs.sum()))
print(miss[["pair", "is_short", "exit_reason", "close_profit", "open_ts"]].to_string(index=False))

# occupancy
span = (win_hi - win_lo).total_seconds() / 3600
def occ(df):
    d = df[(df.open_ts >= win_lo) & (df.open_ts <= win_hi)]
    return (d.close_ts - d.open_ts).dt.total_seconds().sum() / 3600 / span
print("\nwindow %.1f h" % span)
print("occupancy: signals %.0f%% (per pair)  bt1 %.0f%%  live %.0f%%" % (100 * occ(sig_w) / 1, 100 * occ(bt1), 100 * occ(live)))
print("avg duration h: bt1 %.2f  live %.2f" % ((bt1.close_ts - bt1.open_ts).dt.total_seconds().mean() / 3600,
                                               (live.close_ts - live.open_ts).dt.total_seconds().mean() / 3600))
