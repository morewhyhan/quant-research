import requests, time, pandas as pd
proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
def fetch(s):
    out=[]; start=1735689600000; end=1767225600000
    while start<end:
        for attempt in range(4):
            try:
                r=requests.get("https://fapi.binance.com/fapi/v1/fundingRate",
                    params={"symbol":s,"startTime":start,"endTime":end,"limit":1000},
                    proxies=proxies,timeout=45); r.raise_for_status(); d=r.json(); break
            except Exception as e:
                d=None; time.sleep(2)
        if not d: return None
        out+=d
        if len(d)<1000: break
        start=d[-1]["fundingTime"]+1
        time.sleep(0.3)
    return pd.DataFrame(out)
for s in ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]:
    d=fetch(s)
    if d is None or d.empty: print(s,"FAIL"); continue
    d.to_csv(f"/tmp/arb/fund/{s}-api.csv",index=False)
    print(s,"rows",len(d), d.fundingTime.min(), d.fundingTime.max())
