import sqlite3, glob, os
for db in ["/freqtrade/user_data/trades_f40scaled_live.sqlite","/freqtrade/user_data/trades_fixed200_live.sqlite"]:
    if not os.path.exists(db): print(db,"MISSING"); continue
    c=sqlite3.connect(db); cur=c.cursor()
    try:
        n=cur.execute("select count(*) from trades").fetchone()[0]
        last=cur.execute("select pair,open_date,close_date,round(close_profit_abs,2),exit_reason from trades order by id desc limit 4").fetchall()
        tot=cur.execute("select round(sum(close_profit_abs),2) from trades where is_open=0").fetchone()[0]
        print(os.path.basename(db), "n=",n,"sum=",tot)
        for r in last: print("   ",r)
    except Exception as e: print(db,"ERR",e)
