python3 - <<'EOF'
import sqlite3,glob
for f in sorted(glob.glob('/root/ft_userdata/user_data/*.sqlite')):
    try:
        c=sqlite3.connect('file:'+f+'?mode=ro',uri=True)
        n,a,b=c.execute("select count(*),min(open_date),max(close_date) from trades").fetchone()
        print(f.split('/')[-1], n, a, b)
        for row in c.execute("select substr(open_date,1,7) m,count(*),round(sum(close_profit_abs),1) from trades group by m order by m"):
            print("   ",row)
    except Exception as e: print(f,"ERR",e)
EOF
echo "== entrypoint backups"
ls -la /root/ft_userdata/user_data/entrypoint* 2>/dev/null | awk '{print $6,$7,$8,$9}'