#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private
ls cfg_20025_M01.json cfg_20026_M01.json 2>&1
python3 - <<'EOF'
import json,glob
for f in ["cfg_20025_M01.json","cfg_20026_M01.json"]:
    try:
        d=json.load(open(f))
    except Exception as e:
        print(f,"ERR",e); continue
    wl=d.get("exchange",{}).get("pair_whitelist",[])
    print(f,"n=",len(wl),"first",wl[:4],"strategy",d.get("strategy"),"wallet",d.get("dry_run_wallet"),"timerange",d.get("timerange"),"datadir",d.get("datadir"))
print(sorted(glob.glob("cfg_20025_M*.json"))[:3], len(glob.glob("cfg_20025_M*.json")), len(glob.glob("cfg_20026_M*.json")))
EOF