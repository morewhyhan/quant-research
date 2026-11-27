
import json,sqlite3,pandas as pd
w198=set(json.load(open("/tmp/w198.json")))
w200=set(json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))["exchange"]["pair_whitelist"])
t=pd.read_sql("select * from trades where is_open=0",sqlite3.connect("/tmp/v3.sqlite"))
t["od"]=pd.to_datetime(t.open_date,format="mixed",utc=True)
t["cd"]=pd.to_datetime(t.close_date,format="mixed",utc=True)
t["g"]=t.pair.map(lambda p:"only198" if (p in w198 and p not in w200) else ("both" if p in w198 else "only200"))
peak=t.sort_values("od").close_profit_abs.cumsum()
# 峰值 after 326 trades
pre=t.iloc[:326]; post=t.iloc[326:]
print("pre-peak: n=%d net %+.2f  only198 %+.2f  both %+.2f"%(len(pre),pre.close_profit_abs.sum(),
  pre.loc[pre.g=="only198","close_profit_abs"].sum(),pre.loc[pre.g=="both","close_profit_abs"].sum()))
print("post-peak: n=%d net %+.2f  only198 %+.2f  both %+.2f"%(len(post),post.close_profit_abs.sum(),
  post.loc[post.g=="only198","close_profit_abs"].sum(),post.loc[post.g=="both","close_profit_abs"].sum()))
print()
print("top 12 losers:")
print(t.nsmallest(12,"close_profit_abs")[["pair","od","close_profit","close_profit_abs","exit_reason","g"]].to_string())
