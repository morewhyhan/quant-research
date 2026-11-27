#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
ls user_data/data/
echo "=== okx dirs"
ls -d user_data/data/okx* 2>/dev/null || true
echo "=== sample futures files"
ls user_data/data/okx_2026_combined/futures 2>/dev/null | head -3
echo "=== pair diff"
.venv/bin/python -B - <<'EOF'
import json
c = json.load(open('quant-research/data/private/v26-study/config-2x2-fixed.json'))
w = set(c['exchange']['pair_whitelist'])
l = set(open('/tmp/live_pairs.txt').read().split(chr(10)))
print("cfg", len(w), "live", len(l), "in cfg not live", len(w - l), "in live not cfg", len(l - w))
print("cfg only:", sorted(w - l)[:12])
print("live only:", sorted(l - w)[:12])
EOF