import requests, json, time, os
proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
for s in ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]:
    try:
        r=requests.get("https://fapi.binance.com/fapi/v1/fundingRate",
            params={"symbol":s,"startTime":1735689600000,"endTime":1767225600000,"limit":1000},
            proxies=proxies,timeout=40)
        d=r.json()
        print(s, r.status_code, len(d) if isinstance(d,list) else str(d)[:120])
        if isinstance(d,list) and d:
            import pandas as pd
            pd.DataFrame(d).to_csv(f"/tmp/arb/fund/{s}-api.csv",index=False)
    except Exception as e:
        print(s,"ERR",type(e).__name__,str(e)[:100])
