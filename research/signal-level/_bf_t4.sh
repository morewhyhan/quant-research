#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata
rm -f /mnt/d/crypto-data/bin_qv_hist.csv /mnt/d/crypto-data/bin_pools_hist.json
rm -rf /mnt/d/crypto-data/bmfull /mnt/d/crypto-data/bt_bhist /tmp/bt_test
rm -f quant-research/data/private/cfg_bf200_M*.json
.venv/bin/python -m py_compile quant-research/research/signal-level/_bf_qv.py quant-research/research/signal-level/_bf_pool.py quant-research/research/signal-level/_bf_slice.py quant-research/research/signal-level/_bf_cfg.py quant-research/research/signal-level/_bf_res.py && echo COMPILE_OK
bash -n quant-research/research/signal-level/_run_bf_hist.sh && echo BASH_OK
sed -i "s/\r$//" quant-research/research/signal-level/_run_bf_hist.sh
ls -la quant-research/research/signal-level/_run_bf_hist.sh