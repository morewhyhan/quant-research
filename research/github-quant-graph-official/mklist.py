import json, os
seen = {}
n = 0
with open("data/repos.jsonl", encoding="utf-8") as f:
    for line in f:
        n += 1
        try: r = json.loads(line)
        except Exception: continue
        if r.get("fork"): continue
        fn = r.get("full_name")
        if not fn: continue
        if fn not in seen:
            seen[fn] = (r.get("stars") or 0, r.get("layer") or 0, r.get("size") or 0, r.get("lang") or "")
print("lines", n, "unique non-fork", len(seen))
with open("data/all_repos.txt", "w", encoding="utf-8") as f:
    for fn, (s, l, sz, lg) in seen.items():
        f.write("%s\t%d\t%d\t%d\t%s\n" % (fn, s, l, sz, lg))
big = sum(1 for v in seen.values() if v[2] > 40960)
print("size>40MB", big)
