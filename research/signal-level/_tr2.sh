#!/bin/bash
docker exec -i freqtrade python3 - <<'PY'
import sqlite3
c=sqlite3.connect('/freqtrade/user_data/trades_fixed200_live.sqlite')
c.row_factory=sqlite3.Row
rows=c.execute("select id,pair,is_short,stake_amount,open_date,close_date,exit_reason,close_profit,close_profit_abs,is_open from trades order by id").fetchall()
for r in rows:
    print(r["id"], r["pair"], "short" if r["is_short"] else "long", round(r["stake_amount"],2),
          (r["close_date"] or "OPEN"), r["exit_reason"] or "-",
          (round(r["close_profit"]*100,2) if r["close_profit"] is not None else None),
          (round(r["close_profit_abs"],2) if r["close_profit_abs"] is not None else None))
tot=c.execute("select count(*), round(sum(close_profit_abs),2) from trades where is_open=0").fetchone()
print("closed:", tot[0], "net:", tot[1])
PY