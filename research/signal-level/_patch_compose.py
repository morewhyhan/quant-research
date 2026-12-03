import re, sys, io
paths = [
 "/opt/secretary-once/deploy/compose.yaml",
 "/opt/secretary-release-040c4ba/.dev/secretary-service/deploy/compose.yaml",
]
DROP_SERVICES = {"astrbot", "napcat"}
DROP_VOLUMES = {"astrbot_data", "napcat_qq", "napcat_config", "napcat_plugins"}

for p in paths:
    try:
        src = open(p, encoding="utf-8").read()
    except FileNotFoundError:
        print("MISSING", p); continue
    lines = src.splitlines(True)
    out, section, skip = [], None, False
    removed = []
    for ln in lines:
        m_top = re.match(r"^([A-Za-z0-9_.-]+):\s*$", ln)
        if m_top:
            section = m_top.group(1)
            out.append(ln); continue
        if section in ("services", "volumes"):
            m_svc = re.match(r"^  ([A-Za-z0-9_.-]+):\s*$", ln)
            if m_svc:
                name = m_svc.group(1)
                hit = (section == "services" and name in DROP_SERVICES) or (section == "volumes" and name in DROP_VOLUMES)
                skip = hit
                if hit: removed.append(name); continue
            if skip:
                continue
        out.append(ln)
    new = "".join(out)
    if new != src:
        open(p + ".bak.20261128_astrbot_napcat", "w", encoding="utf-8").write(src)
        open(p, "w", encoding="utf-8").write(new)
        print("PATCHED", p, "removed:", removed)
    else:
        print("UNCHANGED", p)
