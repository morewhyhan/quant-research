import shutil, sqlite3, csv, sys, os
src = "/root/ft_userdata/user_data/trades_f40scaled_live.sqlite"
for suf in ("", "-wal"):
    if os.path.exists(src + suf):
        shutil.copy(src + suf, "/tmp/n.sqlite" + suf)
con = sqlite3.connect("/tmp/n.sqlite")
cur = con.execute("select * from trades order by open_date")
w = csv.writer(sys.stdout)
w.writerow([d[0] for d in cur.description])
for r in cur:
    w.writerow(r)
