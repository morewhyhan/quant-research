import json, ccxt, collections
priv=json.load(open("/freqtrade/user_data/config.private.json")); e=priv["exchange"]
ex=ccxt.okx({"apiKey":e["key"],"secret":e["secret"],"password":e["password"],
             "options":{"defaultType":"swap"},"enableRateLimit":True})
import time
end=int(time.time()*1000); start=end-20*86400*1000
rows=[]; before=end
while True:
    r=ex.private_get_account_bills({"instType":"SWAP","limit":100,"before":str(before),"begin":str(start)})
    d=r.get("data",[])
    if not d: break
    rows+=d; before=int(d[-1]["ts"])
    if before<=start or len(d)<100: break
print("bills:",len(rows))
agg=collections.defaultdict(float); cnt=collections.Counter()
for b in rows:
    t=b.get("type"); agg[t]+=float(b.get("pnl") or 0)+float(b.get("fee") or 0); cnt[t]+=1
for t,v in sorted(agg.items(), key=lambda x:-abs(x[1])):
    print(f"  type={t:>3} n={cnt[t]:>4} sum(pnl+fee)={v:+.2f}")
tot=sum(agg.values()); print("total:", round(tot,2))
