import ccxt, json, datetime
def try_it(kw,label):
    try:
        ex=ccxt.okx(kw); m=ex.load_markets()
        out={}
        for s,v in m.items():
            if v.get("swap") and v.get("quote")=="USDT" and v.get("active"):
                out[v["base"]]={"listTime":v["info"].get("listTime"),"cat":v["info"].get("instCategory")}
        json.dump(out,open("/mnt/d/crypto-data/okx_listtime.json","w"),indent=0)
        lt=[int(x["listTime"]) for x in out.values() if x["listTime"]]
        print(label,"OK coins",len(out),"listTime",len(lt),datetime.datetime.utcfromtimestamp(min(lt)/1000).date(),datetime.datetime.utcfromtimestamp(max(lt)/1000).date())
        return True
    except Exception as e:
        print(label,"FAIL",type(e).__name__,str(e)[:120]); return False
try_it({"enableRateLimit":True,"options":{"defaultType":"swap"}},"direct")
try_it({"enableRateLimit":True,"options":{"defaultType":"swap"},"proxies":{"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}},"proxy")
