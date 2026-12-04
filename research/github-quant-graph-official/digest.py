import json, os, re
ROOT=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(ROOT,"data"); SRC=os.path.join(DATA,"src"); RD=os.path.join(DATA,"rd")
rows=json.load(open(os.path.join(DATA,"final.json"),encoding="utf-8"))[:90]
IND=re.compile(r"(ta\.[A-Za-z_]+|talib\.[A-Za-z_]+|qtpylib\.[A-Za-z_]+)")
out=[]
for i,r in enumerate(rows,1):
    fp=os.path.join(SRC,r["repo"].replace("/","__"),r["file"])
    code=open(fp,encoding="utf-8",errors="ignore").read() if os.path.exists(fp) else ""
    m=re.search(r"def populate_entry_trend.*?(?=\n    def |\nclass |\Z)",code,re.S)
    ent=(m.group(0)[:600] if m else "")
    ent=" ".join(ent.split())
    ex=re.search(r"def populate_exit_trend.*?(?=\n    def |\nclass |\Z)",code,re.S)
    exs=" ".join((ex.group(0)[:300] if ex else "").split())
    tf=re.search(r"timeframe\s*=\s*['\"]([^'\"]+)",code)
    sl=re.search(r"stoploss\s*=\s*(-?[\d.]+)",code)
    roi=re.search(r"minimal_roi\s*=\s*\{([^}]*)\}",code)
    inds=sorted(set(IND.findall(code)))[:6]
    rp=os.path.join(RD,r["repo"].replace("/","__")+".md")
    rd=open(rp,encoding="utf-8",errors="ignore").read() if os.path.exists(rp) else ""
    rd=" ".join(rd.split())[:260]
    out.append(f"""### {i}. {r['repo']} :: {r['cls']}  [tot {r['tot']} = rep {r['rep']} + clar {r['clar']} + res {r['res']}]
file: {r['file']} | bt_json {r['bt_json']} bt_files {r['bt_files']} deps {r['deps']} params {r['params']} src {r['src']} range {r['tr']} code {r['code_len']}B
tf {tf.group(1) if tf else '?'} stoploss {sl.group(1) if sl else '?'} roi {roi.group(1)[:60] if roi else '?'} inds {','.join(inds)}
ENTRY {ent[:380]}
EXIT {exs[:160]}
README {rd}
""")
open(os.path.join(DATA,"digest.txt"),"w",encoding="utf-8").write("\n".join(out))
print("rows",len(rows),"chars",sum(len(x) for x in out))
