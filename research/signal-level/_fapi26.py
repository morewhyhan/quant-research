import requests, time, pandas as pd
proxies={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
def fetch(s,start,end):
    out=[]
    while start<end:
        d=None
        for a in range(4):
            try:
                r=requests.get("https://fapi.binance.com/fapi/v1/fundingRate",
                    params={"symbol":s,"startTime":start,"endTime":end,"limit":1000},
                    proxies=proxies,timeout=45); r.raise_for_status(); d=r.json(); break
            except Exception: time.sleep(2)
        if not d: return None
        out+=d
        if len(d)<1000: break
        start=d[-1]["fundingTime"]+1; time.sleep(0.3)
    return pd.DataFrame(out)
for s in ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]:
    d=fetch(s,1767225600000,1793491200000)
    if d is None or d.empty: print(s,"FAIL"); continue
    d.to_csv(f"/tmp/arb/fund/{s}-api26.csv",index=False)
    print(s,len(d),pd.to_datetime(d.fundingTime.min(),unit="ms"),pd.to_datetime(d.fundingTime.max(),unit="ms"))
