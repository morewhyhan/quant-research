import ccxt, json, datetime
ex=ccxt.okx({"enableRateLimit":True,"options":{"defaultType":"swap"},"proxies":{"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}})
m=ex.load_markets()
out={}
for s,v in m.items():
    if v.get("swap") and v.get("quote")=="USDT" and v.get("active"):
        out[v["base"]]={"listTime":v["info"].get("listTime"),"instId":v["id"],"cat":v["info"].get("instCategory"),"ctVal":v["info"].get("ctVal")}
json.dump(out,open("/mnt/d/crypto-data/okx_listtime.json","w"),indent=0)
lt=[int(x["listTime"]) for x in out.values() if x["listTime"]]
print("coins",len(out),"with listTime",len(lt),"earliest",datetime.datetime.utcfromtimestamp(min(lt)/1000),"latest",datetime.datetime.utcfromtimestamp(max(lt)/1000))
