import os,json
D="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_combined/futures"
cfg=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
wl=cfg["exchange"]["pair_whitelist"]
def fn(p):
    b=p.split("/")[0]; return f"{D}/{b}_USDT_USDT-5m-futures.feather"
have=[];miss=[]
for p in wl:
    f=fn(p)
    ok=os.path.exists(f) and os.path.getsize(f)>10000
    (have if ok else miss).append(p)
print(len(have),len(miss))
sh=f"""#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
CFG=quant-research/data/private/live-replica/config.json
DD=user_data/data/okx_2026_tail
mkdir -p $DD
echo "== STEP1 tail 150"
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data --config $CFG --datadir $DD --timeframes 5m --timerange 20261025-20261128 --trading-mode futures --pairs {" ".join(have)} 2>&1 | tail -8
echo "== STEP2 full 50"
PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data --config $CFG --datadir $DD --timeframes 5m --timerange 20260101-20261128 --trading-mode futures --pairs {" ".join(miss)} 2>&1 | tail -8
echo ALL_DOWNLOAD_DONE
"""
open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_dl2026.sh","w").write(sh)
print("written", len(sh))
