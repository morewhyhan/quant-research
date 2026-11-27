import json,time
import pandas as pd, requests
S=requests.Session(); S.proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
S.headers.update({"User-Agent":"Mozilla/5.0","Accept":"application/json"})
def fetch(inst):
    rows=[]; after=""
    for _ in range(40):
        url=f"https://www.okx.com/api/v5/market/history-candles?instId={inst}&bar=1Dutc&limit=100"+(f"&after={after}" if after else "")
        d=S.get(url,timeout=25).json().get("data",[])
        if not d: break
        rows+=d; after=d[-1][0]
        if int(after)<1735689600000: break
        time.sleep(0.15)
    df=pd.DataFrame(rows,columns=["ts","o","h","l","c","v","vc","cv","confirm"])
    df["date"]=pd.to_datetime(df.ts.astype("int64"),unit="ms",utc=True); df["close"]=df.c.astype(float)
    s=df.sort_values("date").set_index("date")["close"]; return s[~s.index.duplicated(keep="last")]
s=fetch("BTC-USDT-SWAP")
print(s.index.min(),s.index.max(),len(s))
print(s.tail(16).round(2).to_string())
s.to_frame("close").to_feather("/tmp/btc_okx_daily.feather")
