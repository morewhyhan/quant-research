python3 - <<'EOF'
import sqlite3
c=sqlite3.connect('file:/root/ft_userdata/user_data/trades_e0v1e_v3_live.sqlite?mode=ro',uri=True)
q=lambda s: c.execute(s).fetchall()
print("v3期间 2026-07-06~09-08:", q("select count(*),round(sum(close_profit_abs),1) from trades where close_date<'2026-09-09'"))
print("空档 09-09~09-16:", q("select count(*),round(sum(close_profit_abs),1) from trades where close_date>='2026-09-09' and close_date<'2026-09-17'"))
print("V5期间 09-17~11-14:", q("select count(*),round(sum(close_profit_abs),1) from trades where close_date>='2026-09-17'"))
print("--- 9月逐日")
for r in q("select substr(close_date,1,10),count(*),round(sum(close_profit_abs),1) from trades where substr(close_date,1,7)='2026-09' group by 1 order by 1"): print("  ",r)
EOF