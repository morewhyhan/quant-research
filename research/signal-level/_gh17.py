import json, os, re, collections
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data"
def load(n):
    out={}
    p=os.path.join(D,n)
    if not os.path.exists(p): return out
    for line in open(p):
        line=line.strip()
        if not line: continue
        d=json.loads(line); out[d["_key"]]=d
    return out
R=load("repos.jsonl"); U=load("users.jsonl")
Q=re.compile(r"freqtrade|backtest|trading|trade|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|signal|indicator|bot\b|price|ohlc", re.I)
nofork=[r for r in R.values() if not r.get("fork")]
rel=[r for r in nofork if Q.search(" ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])]))]
print("users", len(U), "repos(all)", len(R), "nonfork", len(nofork), "relevant", len(rel))
print("repos with stars>=5:", sum(1 for r in rel if (r.get("stars") or 0)>=5))
print("repos with stars>=20:", sum(1 for r in rel if (r.get("stars") or 0)>=20))
print("top relevant:")
for r in sorted(rel, key=lambda x:-(x.get("stars") or 0))[:15]:
    print("  ", r["stars"], r["full_name"], "|", (r.get("desc") or "")[:60])
# per-user repo counts
c=collections.Counter(r.get("owner") for r in nofork)
print("users with >=1 nonfork repo:", len(c))
print("median nonfork repos/user:", sorted(c.values())[len(c)//2] if c else 0)
# users seen multiple times (degree)
seen=collections.Counter()
for line in open(os.path.join(D,"users.jsonl")):
    line=line.strip()
    if line: seen[json.loads(line)["login"]]+=1
print("L1 users:", len(seen), "degree>=1:", sum(1 for v in seen.values() if v>=1))