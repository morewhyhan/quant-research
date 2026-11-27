import json, zipfile, glob, os, pandas as pd, numpy as np
bt_dir = "/mnt/d/crypto-data/bt_replica"
zips = sorted(glob.glob(bt_dir + "/*.zip"), key=os.path.getmtime)
z = zipfile.ZipFile(zips[-1])
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
S = json.loads(z.read(name))["strategy"]
S = S[list(S.keys())[0]]
bt = pd.DataFrame(S["trades"])
print("BACKTEST %s" % zips[-1].split("/")[-1])
print("trades %d  profit_total %.2f pct  final %.2f  winrate %.1f pct  PF %.3f  maxDD %.2f pct"
      % (len(bt), S["profit_total"] * 100, S["final_balance"], S["winrate"] * 100,
         S["profit_factor"], S["max_drawdown_account"] * 100))
bt["open_ts"] = pd.to_datetime(bt.open_timestamp, unit="ms", utc=True).dt.tz_localize(None)
bt["close_ts"] = pd.to_datetime(bt.close_timestamp, unit="ms", utc=True).dt.tz_localize(None)
bt = bt.sort_values("open_ts").reset_index(drop=True)

live = pd.read_csv("/tmp/live_trades.csv")
live["open_ts"] = pd.to_datetime(live.open_date)
live["close_ts"] = pd.to_datetime(live.close_date)
print("\nLIVE trades %d  pnl %.2f U  sum %.2f pct" % (len(live), live.close_profit_abs.sum(), live.close_profit.sum() * 100))
print("live window (UTC) %s -> %s" % (live.open_ts.min(), live.open_ts.max()))
print("bt   window (UTC) %s -> %s" % (bt.open_ts.min(), bt.open_ts.max()))

for d in (bt, live):
    d["k"] = d.pair + "|" + d.open_ts.dt.floor("5min").astype(str)

lo = live.open_ts.min().floor("5min")
b2 = bt[(bt.open_ts >= lo - pd.Timedelta(hours=1)) & (bt.open_ts <= live.open_ts.max() + pd.Timedelta(hours=8))].copy()
print("\nBACKTEST in live window: %d trades  compounded %.2f pct" % (len(b2), ((1 + b2.profit_ratio).prod() - 1) * 100))

m = live.merge(bt[["k", "exit_reason", "profit_ratio", "stake_amount", "open_ts", "close_ts", "pair"]].rename(
    columns={"exit_reason": "exit_bt", "profit_ratio": "ret_bt", "stake_amount": "stake_bt",
             "open_ts": "open_bt", "close_ts": "close_bt", "pair": "pair_bt"}),
    on="k", how="left")
mt = m.dropna(subset=["ret_bt"])
print("\nMATCHED %d/%d (%.1f pct)" % (len(mt), len(live), 100 * len(mt) / len(live)))
if len(mt):
    print("exit reason agree %.1f pct" % (100 * (mt.exit_reason == mt.exit_bt).mean()))
    print("return corr %.3f" % mt[["close_profit", "ret_bt"]].corr().iloc[0, 1])
    d = (mt.close_profit - mt.ret_bt) * 100
    print("mean ret: live %.3f pct  bt %.3f pct  diff %.3f pp" % (
        mt.close_profit.mean() * 100, mt.ret_bt.mean() * 100, d.mean()))
    print("entry delay min: median %.1f  p90 %.1f" % (
        (mt.open_ts - mt.open_bt).dt.total_seconds().div(60).median(),
        (mt.open_ts - mt.open_bt).dt.total_seconds().div(60).abs().quantile(0.9)))
    print("stake live %.1f  bt %.1f" % (mt.stake_amount.mean(), mt.stake_bt.mean()))

un = m[m.ret_bt.isna()]
print("\nUNMATCHED LIVE: %d  (pnl %.2f U)" % (len(un), un.close_profit_abs.sum()))
blocked = 0
for _, r in un.iterrows():
    over = bt[(bt.open_ts <= r["open_ts"] + pd.Timedelta(minutes=5)) & (bt.close_ts >= r["open_ts"])]
    if len(over):
        blocked += 1
        tag = "BLOCKED by %s since %s" % (over.pair.iloc[0], over.open_ts.iloc[0])
    else:
        tag = "NO BT POSITION"
    print("  %-22s %s %-20s %7.2f pct  %s" % (r["pair"], "S" if r["is_short"] else "L", r["exit_reason"], r["close_profit"] * 100, tag))
print("blocked %d / %d" % (blocked, len(un)))

bn = bt[(~bt.k.isin(set(live.k))) & (bt.open_ts >= lo)].copy()
print("\nBACKTEST-ONLY %d trades  sum %.2f pct" % (len(bn), bn.profit_ratio.sum() * 100))
print(bn.assign(p=lambda d: (d.profit_ratio * 100).round(2))[["pair", "is_short", "exit_reason", "p", "open_ts"]].to_string(index=False))
