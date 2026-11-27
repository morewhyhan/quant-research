import sqlite3, sys, json
p="/freqtrade/user_data/trades_f40scaled_live.sqlite"
c=sqlite3.connect(p)
q=lambda s: c.execute(s).fetchall()
print("trades:", q("select is_open,count(*) from trades group by is_open"))
print("sum closed profit:", q("select round(sum(close_profit_abs),2) from trades where is_open=0"))
print("last close:", q("select max(close_date) from trades"))
print("first open:", q("select min(open_date) from trades"))
print("stake avg:", q("select round(avg(stake_amount),2) from trades"))
for r in q("select pair,is_short,open_date,stake_amount,amount,open_rate from trades where is_open=1"):
    print("OPEN:",r)
try:
    cfg=json.load(open("/freqtrade/user_data/config.json"))
    print("wallet cfg:", cfg.get("dry_run_wallet"), "ratio", cfg.get("tradable_balance_ratio"))
except Exception as e:
    print("cfg err", e)
