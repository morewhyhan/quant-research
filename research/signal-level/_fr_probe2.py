import socket, requests
for port in (10810, 10811, 7890):
    s=socket.socket(); s.settimeout(1.5)
    try:
        s.connect(("127.0.0.1",port)); print("port",port,"OPEN")
    except Exception as e:
        print("port",port,"closed",type(e).__name__)
    finally: s.close()
u="https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2025-01.zip"
try:
    r=requests.get(u, timeout=25)
    print("direct HTTP", r.status_code, len(r.content))
except Exception as e:
    print("direct ERR", type(e).__name__, str(e)[:120])
