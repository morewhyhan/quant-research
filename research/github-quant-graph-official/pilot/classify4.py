import ast, hashlib, json, os, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

WORK = "/tmp/pilot"
HERE = os.path.dirname(os.path.abspath(__file__))
TOK = open(os.path.expanduser("~/.gh_token")).read().strip()
BIG = 40 * 1024 * 1024

REPOS = [
 ("freqtrade/freqtrade-strategies","完整"),("davidzr/freqtrade-strategies","完整"),
 ("ACodePorter/freqtrade-future","完整"),("TrickBaker/freqtrade-repos","完整"),
 ("14790897/freqtrade-strategy","完整"),("stash86/freqtrade-strategies","完整"),
 ("iterativv/NostalgiaForInfinity","完整"),("keithorange/HUGE_FreqTrade_Strategy_Collection","完整"),
 ("freqtrade-cn/freq-docker-ubuntu24","样例"),("vaskosmihaylov/nfi-custom-strategies","完整"),
 ("jmrichardson/tuneta","工具"),("cloudQuant/backtrader","平台"),("freqtrade/freqtrade","平台"),
 ("keithorange/PatternPy","因子"),("yli188/WorldQuant_alpha101_code","因子"),
 ("pAulseperformance/awesome-pinescript","非Python"),
]
STDLIB=set(sys.stdlib_module_names)
KNOWN=set("freqtrade ccxt pandas numpy talib ta technical qtpylib scipy sklearn matplotlib plotly requests aiohttp jsonschema sqlalchemy ft_pandas_ta pandas_ta tensorflow torch xgboost lightgbm statsmodels seaborn telegram fastapi flask django yaml dateutil pytz joblib numba pywt hmmlearn cvxpy arch openpyxl pytest requests_cache".split())
OHLCV={"df","dataframe","data","ohlcv","candles","prices","series","close","high","low","open","volume","candle","bars","source","price","ds","mkt","market"}
SAMPLE={"samplestrategy","teststrategy","dummystrategy","exampletrendstrategy","examplestrategy"}

def api(path):
    req=urllib.request.Request("https://api.github.com"+path, headers={"Authorization":"token "+TOK,"User-Agent":"x"})
    return json.load(urllib.request.urlopen(req, timeout=30))

def raw(fn, br, p):
    url="https://raw.githubusercontent.com/%s/%s/%s" % (fn, br, p)
    req=urllib.request.Request(url, headers={"User-Agent":"x"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8","ignore")

def clone(fn):
    d=os.path.join(WORK, fn.replace("/","__"))
    if os.path.isdir(d):
        if os.path.exists(os.path.join(d,".git","HEAD")) and any(not x.startswith(".git") for x in os.listdir(d)):
            return d,"cached"
        subprocess.run(["rm","-rf",d])
    os.makedirs(WORK, exist_ok=True)
    for _ in range(2):
        try:
            r=subprocess.run(["git","clone","-q","--depth","1","https://github.com/%s.git"%fn,d], capture_output=True, text=True, timeout=360)
        except subprocess.TimeoutExpired:
            subprocess.run(["rm","-rf",d]); continue
        if r.returncode==0: return d,"ok"
        subprocess.run(["rm","-rf",d])
    return None,"clone failed"

def local_modules(root):
    mods=set()
    for dp,dn,fn in os.walk(root):
        if ".git" in dp: continue
        for f in fn:
            if f.endswith(".py"):
                rel=os.path.relpath(os.path.join(dp,f),root)
                mods.add(rel[:-3].replace(os.sep,".")); mods.add(os.path.basename(rel)[:-3])
    return mods

def imports_of(t):
    out=set()
    for n in ast.walk(t):
        if isinstance(n,ast.Import):
            for a in n.names: out.add(a.name.split(".")[0])
        elif isinstance(n,ast.ImportFrom):
            if n.level: continue
            if n.module: out.add(n.module.split(".")[0])
    return out

def fixture(rel,cls):
    low=rel.lower()
    if any(s in low for s in ("/test/","/tests/","test_data","/examples/","/example/","/docs/","/doc/")): return True
    return cls.lower() in SAMPLE

def factor_score(t):
    funcs=[n for n in t.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]
    if len(funcs)<5: return 0
    good=0
    for f in funcs:
        args=[a.arg.lower() for a in f.args.args]
        takes=any(a in OHLCV or a.startswith("df") or a in ("o","h","l","c","v") for a in args)
        ret=any(isinstance(n,ast.Return) and n.value is not None for n in ast.walk(f))
        if takes and ret: good+=1
    if good<5: return 0
    if imports_of(t) & {"ccxt","freqtrade"}: return 0
    return good

def analyse_src(src, rel, local):
    try: t=ast.parse(src)
    except SyntaxError: return {"err":"syntax"}
    except Exception as e: return {"err":type(e).__name__}
    cls=[]
    nparam=sum(1 for n in ast.walk(t) if isinstance(n,ast.Call) and (getattr(n.func,"id","") or getattr(n.func,"attr","")).endswith("Parameter"))
    for n in t.body:
        if isinstance(n,ast.ClassDef):
            cls.append({"cls":n.name,"bases":[getattr(b,"id",None) or getattr(b,"attr",None) or "?" for b in n.bases],
                        "meths":sorted(m.name for m in n.body if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef)))})
    un=sorted(m for m in imports_of(t) if m not in STDLIB and m not in KNOWN and m not in local)
    return {"classes":cls,"nparam":nparam,"unresolved":un,"factor":factor_score(t),
            "sha":hashlib.sha256(src.encode("utf-8","ignore")).hexdigest()[:16]}

def scan(fn):
    meta=api("/repos/"+fn); size=meta["size"]*1024; br=meta["default_branch"]
    files=[]
    if size<=BIG:
        d,st=clone(fn)
        if not d: return None,[],st,size
        local=local_modules(d)
        for dp,dn,fs in os.walk(d):
            if ".git" in dp: continue
            for f in fs:
                if f.endswith(".py"):
                    p=os.path.join(dp,f); rel=os.path.relpath(p,d)
                    files.append((rel,open(p,encoding="utf-8",errors="ignore").read()))
        return local,files,st,size
    tree=api("/repos/%s/git/trees/%s?recursive=1"%(fn,br))
    local={os.path.basename(x["path"])[:-3] for x in tree.get("tree",[]) if x["path"].endswith(".py")}
    cand=[x["path"] for x in tree.get("tree",[]) if x["path"].endswith(".py") and x.get("size",0)<3000000]
    cand.sort(key=lambda p:(0 if re.search(r"strateg|signal|entry|bot|trade|nostalgia|nfx",p,re.I) else 1, p))
    for p in cand[:60]:
        try: files.append((p,raw(fn,br,p)))
        except Exception: pass
    return local,files,"tree-raw(size=%.1fMB)"%(size/1048576),size

def classify(item):
    fn,expect=item
    try: local,files,st,size=scan(fn)
    except Exception as e: return {"repo":fn,"expect":expect,"verdict":"下载失败","note":str(e)[:80]}
    if files is None: return {"repo":fn,"expect":expect,"verdict":"下载失败","note":st}
    strats,frags,samples,facts,bad,syn,seen=[],[],[],[],[],0,set()
    for rel,src in files:
        info=analyse_src(src,rel,local)
        if info.get("err"):
            if info["err"]=="syntax": syn+=1
            continue
        if info["unresolved"]: bad.append((rel,info["unresolved"][:3]))
        for c in info["classes"]:
            base=any(b in ("IStrategy","Strategy","IStrategyBase") for b in c["bases"])
            hi="populate_indicators" in c["meths"]; he=("populate_entry_trend" in c["meths"]) or ("populate_buy_trend" in c["meths"])
            hx=("populate_exit_trend" in c["meths"]) or ("custom_exit" in c["meths"]) or ("populate_sell_trend" in c["meths"])
            if not (base or (he and hi)): continue
            k=info["sha"]+"|"+c["cls"]
            if k in seen: continue
            seen.add(k)
            row={"file":rel,"cls":c["cls"],"params":info["nparam"],"missing":[x for x,ok in (("ind",hi),("entry",he),("exit",hx)) if not ok]}
            if fixture(rel,c["cls"]): samples.append(row)
            elif he and hi and hx: strats.append(row)
            else: frags.append(row)
        if info["factor"] and not info["classes"]: facts.append({"file":rel,"nfunc":info["factor"]})
    if strats: v="完整策略"
    elif frags: v="片段"
    elif samples: v="样例"
    elif facts: v="因子"
    elif syn: v="无法解析"
    else: v="非策略"
    return {"repo":fn,"expect":expect,"verdict":v,"npy":len(files),"sizeMB":round(size/1048576,1),
            "nstrat":len(strats),"strats":strats[:4],"nfrag":len(frags),"frags":frags[:2],
            "nsample":len(samples),"nfact":len(facts),"facts":facts[:2],"syntax":syn,"bad":bad[:2],"note":st}

res=[]
with ThreadPoolExecutor(max_workers=5) as ex:
    for r in ex.map(classify,REPOS):
        res.append(r); print("%-46s %-8s -> %-6s py=%-4s strat=%-4s frag=%-4s samp=%-3s fact=%-3s %s"%(
          r["repo"],r["expect"],r["verdict"],r.get("npy"),r.get("nstrat"),r.get("nfrag"),r.get("nsample"),r.get("nfact"),r.get("note")),flush=True)
json.dump(res,open(os.path.join(HERE,"results3.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
