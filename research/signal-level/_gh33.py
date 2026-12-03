import json,os,re,collections
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data"
RM="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/readmes"
def raw(n):
    p=os.path.join(D,n); out=[]
    if os.path.exists(p):
        for line in open(p):
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out
R={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
CORE=re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
quant=[r for r in R.values() if not r.get("fork") and CORE.search(txt(r))]
STRAT=re.compile(r"strateg|策略", re.I)
FACT=re.compile(r"factor|alpha|因子|alphalens|feature store", re.I)
BT=re.compile(r"freqtrade|backtrader|vectorbt|backtest", re.I)
print("quant", len(quant))
print("name/desc mentions strategy:", sum(1 for r in quant if STRAT.search(txt(r))))
print("  freqtrade-related:", sum(1 for r in quant if re.search(r"freqtrade", txt(r), re.I)))
print("  backtest-related:", sum(1 for r in quant if BT.search(txt(r))))
print("name/desc mentions factor/alpha:", sum(1 for r in quant if FACT.search(txt(r))))
print("stars>=5 quant:", sum(1 for r in quant if (r.get("stars") or 0)>=5))