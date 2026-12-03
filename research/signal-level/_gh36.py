import json,os,re
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data"
def raw(n):
    p=os.path.join(D,n); out=[]
    if os.path.exists(p):
        for line in open(p):
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out
R={}; S={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
for c in raw("code.jsonl"): S[c["full_name"]]=c
CORE=re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
quant=[r for r in R.values() if not r.get("fork") and CORE.search(txt(r))]
qn={r["full_name"] for r in quant}
strategy=[fn for fn,c in S.items() if c["is_strategy"] and fn in qn]
factor=[fn for fn,c in S.items() if c["has_factor"] and fn in qn]
nopy=[r["full_name"] for r in quant if r["full_name"] not in S]
print("quant total", len(quant))
print("with strategy code", len(strategy))
print("with factor code", len(factor))
print("strategy AND factor", len(set(strategy)&set(factor)))
print("no .py files at all", len(nopy))
print("neither strategy nor factor (tools/docs/data):", len([1 for r in quant if r["full_name"] not in set(strategy)|set(factor)]))