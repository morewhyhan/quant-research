import subprocess,json,ccxt
out=subprocess.run([".venv/bin/freqtrade","test-pairlist","-c","quant-research/data/private/live-steady/config.json","--print-json"],
 cwd="/mnt/c/Users/why/Desktop/ft_userdata",capture_output=True,text=True).stdout
j=None
for line in reversed(out.strip().splitlines()):
    if line.strip().startswith('['):
        try: j=json.loads(line); break
        except Exception: pass
okx=ccxt.okx({"enableRateLimit":True,"options":{"defaultType":"swap"}})
okx.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
raw=okx.publicGetPublicInstruments({"instType":"SWAP"})["data"]
cat={x["instId"].replace("-SWAP","").replace("-","/")+":USDT":x.get("instCategory") for x in raw}
bad=[p for p in j if cat.get(p)!="1"]
good=[p for p in j if cat.get(p)=="1"]
print("pairs",len(j),"crypto",len(good),"non-crypto",len(bad))
print("非加密示例:",bad[:25])
print("前200里非加密个数:",len([p for p in j[:200] if cat.get(p)!="1"]))
