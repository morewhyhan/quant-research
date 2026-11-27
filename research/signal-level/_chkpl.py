import subprocess,json,re,sys
out=subprocess.run([".venv/bin/freqtrade","test-pairlist","-c","quant-research/data/private/live-steady/config.json","--print-json"],
 cwd="/mnt/c/Users/why/Desktop/ft_userdata",capture_output=True,text=True).stdout
m=re.search(r"\[[\s\S]*\]",out[out.rfind("[[") if "[[" in out else 0:])
txt=out.strip().splitlines()
j=None
for line in reversed(txt):
    if line.strip().startswith('['):
        try: j=json.loads(line); break
        except Exception: pass
print("pairs",len(j) if j else None)
import ccxt
okx=ccxt.okx({"enableRateLimit":True,"options":{"defaultType":"swap"}})
okx.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
raw=okx.publicGetPublicInstruments({"instType":"SWAP"})["data"]
cat={x["instId"].replace("-SWAP","").replace("-","/"):x.get("instCategory") for x in raw}
if j:
    bad=[p for p in j if cat.get(p)!="1"]
    print("非加密(category!=1):",len(bad)); print(bad[:30])
    print("加密:",len(j)-len(bad))
