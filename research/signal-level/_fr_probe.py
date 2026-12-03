import io, zipfile, requests
P={"http":"http://127.0.0.1:10810","https":"http://127.0.0.1:10810"}
tests=["BTCUSDT/2021-01","BTCUSDT/2025-01","ETHUSDT/2026-03","1000PEPEUSDT/2025-06","MYXUSDT/2025-01","BTCUSDT/2020-01"]
for t in tests:
    s,m=t.split("/")
    u="https://data.binance.vision/data/futures/um/monthly/fundingRate/%s/%s-fundingRate-%s.zip"%(s,s,m)
    try:
        r=requests.get(u,proxies=P,timeout=40)
        if r.status_code!=200:
            print(t,"HTTP",r.status_code,len(r.content)); continue
        z=zipfile.ZipFile(io.BytesIO(r.content)); n=z.namelist()[0]
        head=z.read(n).decode().splitlines()[:3]
        print(t,"OK",len(r.content),"file",n,"|",head)
    except Exception as e:
        print(t,"ERR",type(e).__name__,str(e)[:90])
