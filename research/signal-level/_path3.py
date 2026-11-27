import json, zipfile, glob, os, pandas as pd
z = zipfile.ZipFile(sorted(glob.glob("/mnt/d/crypto-data/bt_rep2/*.zip"), key=os.path.getmtime)[-1])
n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
S=json.loads(z.read(n))["strategy"]; S=S[list(S.keys())[0]]
bt=pd.DataFrame(S["trades"]).sort_values("close_timestamp").reset_index(drop=True)
bt["ts"]=pd.to_datetime(bt.close_timestamp,unit="ms",utc=True)
bt["e"]=1000*(1+bt.profit_ratio).cumprod()
bt["peak"]=bt["e"].cummax(); bt["dd"]=1-bt["e"]/bt["peak"]
imax=bt["e"].idxmax(); imin=bt["dd"].idxmax()
print("peak %.1f at idx %d %s" % (bt["e"][imax], imax, bt["ts"][imax]))
print("trough %.1f at idx %d %s dd %.1f%%" % (bt["e"][imin], imin, bt["ts"][imin], bt["dd"][imin]*100))
print()
for i in range(imax, imin+1):
    r=bt.loc[i]
    print("  %s %-20s %-6s %7.2f%%  eq %.0f" % (str(r.ts)[:16], r.pair.split("/")[0], "SHORT" if r.is_short else "LONG", r.profit_ratio*100, r.e))
print()
print("big losses <=-10%%: %d of %d losses; side %s" % ((bt.profit_ratio<=-0.10).sum(), (bt.profit_ratio<0).sum(), bt[bt.profit_ratio<=-0.10].is_short.value_counts().to_dict()))
