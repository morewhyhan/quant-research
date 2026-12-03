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
R={}; C={}; T2={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
for c in raw("code.jsonl"): C[c["full_name"]]=c
for t in raw("trees2.jsonl"): T2[t["_key"]]=t
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
STRW=re.compile(r"strateg|strategies|策略|ea\b|expert advisor", re.I)
FACW=re.compile(r"factor|alpha|因子|alphalens|alpha101", re.I)
py_strat=[fn for fn,c in C.items() if c["is_strategy"] and (c.get("strategy_files") or [])]
py_strat_any=[fn for fn,c in C.items() if c["is_strategy"]]
pine=[fn for fn,t in T2.items() if (t["npine"] or 0)>0]
pine_strat=[fn for fn in pine if STRW.search(txt(R[fn]))]
mql=[fn for fn,t in T2.items() if (t["nmql"] or 0)>0]
fac=[fn for fn,t in T2.items() if (t.get("factor_files") or [])]
fac_named=[fn for fn,t in T2.items() if FACW.search(txt(R[fn]))]
print("total quant", len(T2))
print("py strategy (IStrategy/populate_)", len(py_strat_any), " of which strategy-named file", len(py_strat))
print("pine repos", len(pine), " pine+strategy word", len(pine_strat))
print("mql repos", len(mql))
print("factor-file repos", len(fac), " factor-named", len(fac_named))
print("ipynb-only research", sum(1 for t in T2.values() if (t["npy"] or 0)==0 and (t["nipynb"] or 0)>0))
print("--- top pine strategy repos")
for fn in sorted(pine_strat, key=lambda f:-(R[f].get("stars") or 0))[:15]:
    print(R[fn].get("stars"), fn, "|", (R[fn].get("desc") or "")[:60])
print("--- factor repos by name")
for fn in sorted(fac_named, key=lambda f:-(R[f].get("stars") or 0))[:20]:
    print(R[fn].get("stars"), fn, "|", (R[fn].get("desc") or "")[:60])
print("--- factor-file repos top")
for fn in sorted(fac, key=lambda f:-(R[f].get("stars") or 0))[:20]:
    print(R[fn].get("stars"), fn, T2[fn]["factor_files"][:3])