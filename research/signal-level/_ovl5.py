
import json,sqlite3,pandas as pd
w198=set(json.load(open("/tmp/w198.json")))
c=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
w200=set(c["exchange"]["pair_whitelist"])
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
def grp(p):
    if p in w200 and p in w198: return "both"
    if p in w200: return "only200"
    if p in w198: return "only198"
    return "neither"
t["g"]=t.pair.map(grp)
print(t.groupby("g").agg(n=("close_profit","size"),sum_pct=("close_profit","sum"),mean_pct=("close_profit","mean"),abs_usdt=("close_profit_abs","sum")).to_string())
print()
print("neither pairs:", sorted(set(t.loc[t.g=="neither","pair"]))[:20])
