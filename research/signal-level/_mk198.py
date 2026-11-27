
import json,glob,os
w=json.load(open("/tmp/w198.json"))
have=set()
for p in glob.glob("/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_full/futures/*-5m-futures.feather"):
    have.add(os.path.basename(p).split("-")[0].replace("_USDT_USDT",""))
miss=[p for p in w if p.split("/")[0] not in have]
sh=["#!/bin/bash","cd /mnt/c/Users/why/Desktop/ft_userdata",
"CFG=quant-research/data/private/live-replica/config.json",
"DD=user_data/data/okx_2026_full",
"PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data --config $CFG --datadir $DD --timeframes 5m --timerange 20260701-20261115 --trading-mode futures --pairs "+" ".join(miss),
"echo DONE"]
open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_dl198.sh","w").write("\n".join(sh)+"\n")
# config with 198 list
c=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
c["exchange"]["pair_whitelist"]=w
json.dump(c,open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/cfg_v3live198.json","w"),indent=1)
print("pairs to download",len(miss))
print("cfg written, whitelist",len(c["exchange"]["pair_whitelist"]))
