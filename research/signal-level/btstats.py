"""Read freqtrade backtest exports and print a one-line summary each."""
from __future__ import annotations

import json
import sys

import pandas as pd

for path in sys.argv[1:]:
    with open(path) as f:
        d = json.load(f)
    st = next(iter(d["strategy"].values()))
    name = st.get("strategy_name", path)
    print(f"{name:32s} profit {st['profit_total']*100:8.1f}%  pf {st['profit_factor']:5.2f}  "
          f"dd {st['max_drawdown_account']*100:6.2f}%  trades {st['total_trades']:5d}  "
          f"win {st['wins']/max(st['total_trades'],1)*100:5.1f}%  ev {st['profit_total']/max(st['total_trades'],1)*100:+.3f}%")
