#!/bin/bash
ls /mnt/d/crypto-data/bt_pt_2025/
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python - <<'EOF'
import json, glob
f = sorted(glob.glob('/mnt/d/crypto-data/bt_pt_2025/*.json'))
print(f)
if f:
    d = json.load(open(f[0]))
    print(list(d.keys())[:30])
EOF