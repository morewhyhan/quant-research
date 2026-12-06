import json
tot=unres=noparam=noidx=legacy=nosl=noroi=0
for l in open("data/classified.jsonl", encoding="utf-8"):
    r=json.loads(l)
    for s in (r.get("strats") or []):
        tot+=1
        if s.get("unres"): unres+=1
        if not (s.get("params") or 0): noparam+=1
        if (s.get("nind") or 0)==0: noidx+=1
        if s.get("legacy"): legacy+=1
        if not s.get("sl"): nosl+=1
        if not s.get("roi"): noroi+=1
print("total", tot)
for k,v in [("unresolved imports",unres),("no *Parameter",noparam),("no indicator",noidx),("legacy API (buy/sell_trend)",legacy),("no stoploss",nosl),("no minimal_roi",noroi)]:
    print("%-28s %5d  %5.1f%%" % (k, v, 100.0*v/tot))
