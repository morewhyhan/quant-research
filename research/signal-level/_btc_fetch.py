import json,urllib.request,time,os
import pandas as pd
PROXY={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
op=urllib.request.build_opener(urllib.request.ProxyHandler(PROXY))
rows=[]; after=""
for _ in range(20):
    url=f"https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT-SWAP&bar=1D&limit=100"+(f"&after={after}" if after else "")
    d=json.loads(op.open(url,timeout=20).read())["data"]
    if not d: break
    rows+=d; after=d[-1][0]
    if int(after)<1735689600000: break
    time.sleep(0.2)
df=pd.DataFrame(rows,columns=["ts","o","h","l","c","v","vc","cv","confirm"])
df["date"]=pd.to_datetime(df.ts.astype("int64"),unit="ms",utc=True); df["close"]=df.c.astype(float)
df=df.sort_values("date").set_index("date")["close"]
df=df[~df.index.duplicated(keep="last")]
print(df.index.min(),df.index.max(),len(df))
df.to_frame("close").to_feather("/tmp/btc_okx_daily.feather")
print(df.tail(20).round(2).to_string())
