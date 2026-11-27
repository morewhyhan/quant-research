import json, zipfile, glob, os, sys, pandas as pd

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

live = pd.read_csv("/tmp/live_trades.csv")
live["open_ts"] = pd.to_datetime(live.open_date)
live["close_ts"] = pd.to_datetime(live.close_date)
live["is_short"] = live.is_short.astype(int)
live["k"] = live.pair + "|" + live.open_ts.dt.floor("5min").astype(str)
print("LIVE  n=%d  pnl %.2f U  sum %.2f pct  side %s" % (
    len(live), live.close_profit_abs.sum(), live.close_profit.sum() * 100,
    live.is_short.value_counts().to_dict()))

for d in sys.argv[1:]:
    bt, S = load(d)
    print("\n== %s" % os.path.basename(d))
    print("trades %d  profit %.2f pct  PF %.3f  win %.1f pct  maxDD %.2f pct  duration %s  side %s" % (
        len(bt), S["profit_total"] * 100, S["profit_factor"], S["winrate"] * 100,
        S["max_drawdown_account"] * 100, S.get("avg_trade_duration", "?"), bt.is_short.value_counts().to_dict()))
    print("tags:", bt.enter_tag.value_counts().to_dict())
    m = live.merge(bt[["k", "profit_ratio", "exit_reason", "open_ts"]].rename(
        columns={"profit_ratio": "ret_bt", "exit_reason": "exit_bt", "open_ts": "open_bt"}), on="k", how="left")
    mt = m.dropna(subset=["ret_bt"])
    print("matched %d/%d  (bt matched %d/%d)" % (len(mt), len(live), mt.k.nunique(), len(bt)))
    if len(mt):
        print("  exit agree %.0f pct   mean live %.3f vs bt %.3f pct   corr %.3f" % (
            100 * (mt.exit_reason == mt.exit_bt).mean(),
            mt.close_profit.mean() * 100, mt.ret_bt.mean() * 100,
            mt[["close_profit", "ret_bt"]].corr().iloc[0, 1]))
        print("  sum live %.2f pct   sum bt(matched) %.2f pct" % (
            mt.close_profit.sum() * 100, mt.ret_bt.sum() * 100))
    # tolerance match
    hits = 0
    for _, r in live.iterrows():
        c = bt[(bt.pair == r.pair) & (bt.is_short == r.is_short) &
               (bt.open_ts >= r.open_ts - pd.Timedelta(minutes=10)) &
               (bt.open_ts <= r.open_ts + pd.Timedelta(minutes=10))]
        if len(c):
            hits += 1
    print("within 10min same side: %d/%d" % (hits, len(live)))
