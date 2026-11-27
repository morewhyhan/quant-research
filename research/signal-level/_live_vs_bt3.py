import json, zipfile, pandas as pd, numpy as np
p = "/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"
z = zipfile.ZipFile(p)
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
S = json.loads(z.read(name))["strategy"]
S = S[list(S.keys())[0]]
print("max_drawdown_account %.3f  max_dd_abs %s" % (S.get("max_drawdown_account", np.nan), S.get("max_drawdown_abs")))
print("trades_per_day %.2f  days %s  final_balance %s" % (S["trades_per_day"], S["backtest_days"], S["final_balance"]))
dp = pd.DataFrame(S["daily_profit"], columns=["date", "profit"])
dp["date"] = pd.to_datetime(dp["date"])
eq = S["starting_balance"] + dp["profit"].cumsum()
rets = dp["profit"] / eq.shift(1).fillna(S["starting_balance"])
# worst rolling 10-calendar-day compounded return
idx = dp.set_index("date")["profit"]
roll = idx.rolling("10D").sum()
print("worst 10-day abs PnL: %.2f USDT (start 1000)" % roll.min())
# convert: worst 10-day window return approx
w = rets.rolling(10).sum()
print("worst 10-trading-day sum of rets: %.1f%%" % (100 * rets.rolling(10).sum().min()))
print("best 10-day: %.1f%%" % (100 * rets.rolling(10).sum().max()))
print("daily ret sd %.3f%%  mean %.3f%%" % (100*rets.std(), 100*rets.mean()))
print("worst single day: %.1f%%" % (100*rets.min()))
print("negative-day share %.1f%%" % (100*(rets<0).mean()))
