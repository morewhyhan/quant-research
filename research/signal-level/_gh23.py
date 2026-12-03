import json,os,re,collections
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data"
def load(n):
    out={}
    p=os.path.join(D,n)
    if not os.path.exists(p): return out
    for line in open(p):
        line=line.strip()
        if line: d=json.loads(line); out[d["_key"]]=d
    return out
R=load("repos.jsonl"); U=load("users.jsonl")
Q=re.compile(r"freqtrade|backtest|trading|trade|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|signal|indicator|bot\b|price|ohlc", re.I)
def qs(r):
    t=" ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return len(set(m.group(0).lower() for m in Q.finditer(t)))
nofork=[r for r in R.values() if not r.get("fork")]
print("repos",len(R),"nofork",len(nofork))
c=collections.Counter(qs(r) for r in nofork)
print("qscore dist", sorted(c.items())[:8])
for th in (1,2,3):
    sel=[r for r in nofork if qs(r)>=th]
    print("qscore>=",th,"count",len(sel),"stars>=5",sum(1 for r in sel if (r.get("stars") or 0)>=5),"stars>=20",sum(1 for r in sel if (r.get("stars") or 0)>=20))
print("layers of users", collections.Counter(u.get("layer") for u in U.values()))