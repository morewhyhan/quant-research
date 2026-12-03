import json,os,re,collections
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
FT=[fn for fn,c in S.items() if c["is_strategy"]]
FA=[fn for fn,c in S.items() if c["has_factor"]]
print("repos with code scanned:", len(S))
print("freqtrade-like strategy code:", len(FT))
print("  with IStrategy word (approx):", sum(1 for fn in FT if any("strateg" in f.lower() for f in (S[fn]["strategy_files"] or [""]))))
print("factor-ish code:", len(FA))
print("both:", len(set(FT)&set(FA)))
print("--- top strategies by stars")
for fn in sorted(FT, key=lambda f: -(R[f].get("stars") or 0))[:35]:
    print(R[fn].get("stars"), fn, "|", (R[fn].get("desc") or "")[:65])
print("--- top factors by stars")
for fn in sorted(FA, key=lambda f: -(R[f].get("stars") or 0))[:20]:
    print(R[fn].get("stars"), fn, "|", (R[fn].get("desc") or "")[:65])