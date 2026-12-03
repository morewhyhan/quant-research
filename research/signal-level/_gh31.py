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
def readme(fn):
    p=os.path.join(RM, fn.replace("/","__"), "README.md")
    if os.path.exists(p):
        try: return open(p, encoding="utf-8", errors="ignore").read()[:6000]
        except Exception: return ""
    return ""
CORE=re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
quant=[r for r in R.values() if not r.get("fork") and CORE.search(txt(r))]
print("quant", len(quant))
STRAT=re.compile(r"strateg|策略|signal|entry|exit|grid|martingale|arbitrage|scalping|swing|trend.?following|mean.?revers|breakout|pump|bot\b", re.I)
FACT=re.compile(r"factor|alpha|因子|feature|cross.?sectional|IC\b|signal research|predict|machine learning|LSTM|neural", re.I)
TOOL=re.compile(r"framework|library|api|wrapper|sdk|connector|install|docker|config|setup|guide|tutorial|awesome|course|learn", re.I)
DATA=re.compile(r"dataset|data|history|historical|download|crawler|scraper", re.I)
def cls(r):
    t=txt(r); d=readme(r["full_name"]); body=d[:4000]
    s=len(STRAT.findall(t))*2+len(STRAT.findall(body))
    f=len(FACT.findall(t))*2+len(FACT.findall(body))
    o=len(TOOL.findall(t))*2+len(TOOL.findall(body))
    dd=len(DATA.findall(t))*2+len(DATA.findall(body))
    scores={"strategy":s,"factor":f,"tool":o,"data":dd}
    k=max(scores,key=scores.get)
    return k if scores[k]>0 else "other", scores, bool(d)
c=collections.Counter(); has=collections.Counter()
rows=[]
for r in quant:
    k,s,hd=cls(r); c[k]+=1; has[k]+=hd
    rows.append((k,r,s,hd))
print(c)
for k in c: print(k,"with readme",has[k])
print("--- top strategy candidates")
for k,r,s,hd in sorted([x for x in rows if x[0]=="strategy"], key=lambda x:-(x[1].get("stars") or 0))[:40]:
    print(r.get("stars"), r["full_name"], "|", (r.get("desc") or "")[:70], "| readme", hd)
print("--- top factor candidates")
for k,r,s,hd in sorted([x for x in rows if x[0]=="factor"], key=lambda x:-(x[1].get("stars") or 0))[:25]:
    print(r.get("stars"), r["full_name"], "|", (r.get("desc") or "")[:70], "| readme", hd)