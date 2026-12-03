import re
paths = [
 "/opt/secretary-once/deploy/compose.yaml",
 "/opt/secretary-release-040c4ba/.dev/secretary-service/deploy/compose.yaml",
]
DROP_VOL_LINE = re.compile(r"^  (astrbot_data|napcat_qq|napcat_config|napcat_plugins):\s*\{\}\s*$")
for p in paths:
    src = open(p, encoding="utf-8").read()
    lines = src.splitlines(True)
    out = []
    for ln in lines:
        if DROP_VOL_LINE.match(ln):
            continue
        out.append(ln)
    new = "".join(out)
    # drop depends_on references to removed services
    new = re.sub(r"^\s+-\s+(astrbot|napcat)\s*$\n", "", new, flags=re.M)
    # drop env lines that only point at removed services
    if new != src:
        open(p, "w", encoding="utf-8").write(new)
        print("PATCHED2", p)
    else:
        print("UNCHANGED", p)
    txt = open(p).read()
    for name in ("astrbot", "napcat"):
        if name in txt:
            for i, ln in enumerate(txt.splitlines(), 1):
                if name in ln:
                    print(f"  still mentions {name} at {p}:{i}: {ln.strip()[:80]}")
