
import json
a=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/E0V1E64_V26_F40_FINAL.json"))
b=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/live-replica/E0V1E64_V26_F40SCALED_LIVE.json"))
def flat(d,p=""):
    o={}
    for k,v in d.items():
        if isinstance(v,dict): o.update(flat(v,p+k+"."))
        else: o[p+k]=v
    return o
fa,fb=flat(a["params"]),flat(b["params"])
keys=sorted(set(fa)|set(fb))
diff=[(k,fa.get(k),fb.get(k)) for k in keys if fa.get(k)!=fb.get(k)]
print("n params",len(fa),len(fb),"diffs",len(diff))
for k,x,y in diff[:40]: print(k,"|FINAL",x,"|LIVE",y)
print(json.dumps({k:v for k,v in b.items() if k not in ("params",)},ensure_ascii=False)[:300])
