
import zipfile,glob,json,pandas as pd,numpy as np
z=sorted(glob.glob("/mnt/d/crypto-data/bt_v3live/*.zip"))[-1]
f=zipfile.ZipFile(z); d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json") and "config" not in n][0]))
st=d["strategy"]; st=st if "trades" in st else st[[k for k in st if isinstance(st[k],dict) and "trades" in st[k]][0]]
b=pd.DataFrame(st["trades"])
t=pd.read_sql("select * from trades where is_open=0",__import__("sqlite3").connect("/tmp/v3.sqlite"))
for name,x,pr in (("LIVE",t,"close_profit"),("REPLICA",b,"profit_ratio")):
    w=x.loc[x[pr]>0,pr]*100; l=x.loc[x[pr]<=0,pr]*100
    print("%s n=%d win%%=%.1f  win mean %+.2f%%  loss mean %+.2f%%  |  top10%% mean %+.2f%%  bottom10%% mean %+.2f%%"%(
        name,len(x),100*len(w)/len(x),w.mean(),l.mean(),x[pr].nlargest(int(len(x)*0.1)).mean()*100,x[pr].nsmallest(int(len(x)*0.1)).mean()*100))
    print("   sum pp %+.1f ; sum of wins %+.1f ; sum of losses %+.1f"%(x[pr].sum()*100,w.sum(),l.sum()))
