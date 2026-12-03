#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | tail -5
git add -A research/binance-monthly-2025 research/README.md research/signal-level/_bin_*.py research/signal-level/_run_b200*.sh research/signal-level/_run_slice.sh research/signal-level/_run_binex*.sh research/signal-level/_b*.sh research/signal-level/_probe_bin.py research/signal-level/_run_probe.sh data/private/cfg_b200_25_M01.json data/private/cfg_b200_25_M02.json data/private/cfg_b200_25_M03.json data/private/cfg_b200_25_M04.json data/private/cfg_b200_25_M05.json data/private/cfg_b200_25_M06.json data/private/cfg_b200_25_M07.json data/private/cfg_b200_25_M08.json data/private/cfg_b200_25_M09.json data/private/cfg_b200_25_M10.json data/private/cfg_b200_25_M11.json data/private/cfg_b200_25_M12.json 2>/dev/null
git -c user.name=why -c user.email=why@local commit -q -m "research: binance 2025 fixed-200 monthly rolling pool" && echo COMMITTED
git push -q origin main 2>&1 | tail -3; echo PUSH_RC=$?
git log --oneline -1