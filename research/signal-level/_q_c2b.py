import json
B="/mnt/c/Users/why/Desktop/ft_userdata"
c=json.load(open("/mnt/d/crypto-data/cov26.json"))
def sh(name,timerange,pairs):
    lst=" ".join(f"{b}/USDT:USDT" for b in pairs)
    return ("PYTHONWARNINGS=ignore .venv/bin/python -m freqtrade download-data --config quant-research/data/private/cfg_2026_prior.json "
            "--datadir user_data/data/okx_2026_dl --timeframes 5m --timerange "+timerange+" --trading-mode futures --pairs "+lst+
            " 2>&1 | tail -3\necho "+name+"_DONE\n")
s="#!/bin/bash\ncd /mnt/c/Users/why/Desktop/ft_userdata\nmkdir -p user_data/data/okx_2026_dl\n"
s+=sh("only12","20260701-20261128",c["only12"])
s+=sh("onlyc","20260101-20261128",c["onlyc"])
s+="echo ALL_DL_DONE\n"
open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_q_c2.sh","w").write(s)
print("ok",len(c["only12"]),len(c["onlyc"]))
