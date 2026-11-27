import json
B="/mnt/c/Users/why/Desktop/ft_userdata"
c=json.load(open("/mnt/d/crypto-data/cov26.json"))
cfg=json.load(open(f"{B}/quant-research/data/private/cfg_2026_prior.json"))
def sh(name,timerange,pairs):
    lst=" ".join(f"{b}/USDT:USDT" for b in pairs)
    return f"""PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data --config quant-research/data/private/cfg_2026_prior.json --datadir user_data/data/okx_2026_dl --timeframes 5m --timerange {timerange} --trading-mode futures --pairs {lst} 2>&1 | tail -3
echo {name}_DONE
"""
s="#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
mkdir -p user_data/data/okx_2026_dl
"
s+=sh("only12","20260701-20261128",c["only12"])
s+=sh("onlyc","20260101-20261128",c["onlyc"])
s+="echo ALL_DL_DONE
"
open(f"{B}/quant-research/research/signal-level/_q_c2.sh","w").write(s)
print("ok",len(c["only12"]),len(c["onlyc"]))
