#!/bin/bash
set -e
cd /mnt/c/Users/why/Desktop/ft_userdata
SP=quant-research/strategies/e0v1e/v26-2x2
mkdir -p quant-research/data/private/live-replica
rm -rf /tmp/replica_strat
scp -q -r root@162.211.183.120:/root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE /tmp/replica_strat
echo "=== fetched"
ls /tmp/replica_strat
mkdir -p $SP/live-replica
cp /tmp/replica_strat/*.py $SP/live-replica/
.venv/bin/python -B - <<'EOF'
import json
base = json.load(open('quant-research/data/private/v26-study/config-2x2-fixed.json'))
live = [x for x in open('/tmp/live_pairs.txt').read().split(chr(10)) if x]
base['exchange']['pair_whitelist'] = live
base['dry_run_wallet'] = 288.74
base['strategy'] = 'E0V1E64_V26_F40SCALED_LIVE'
base['max_open_trades'] = 1
base['stake_amount'] = 'unlimited'
json.dump(base, open('quant-research/data/private/live-replica/config.json','w'), indent=1)
print("wrote config with", len(live), "pairs, wallet", base['dry_run_wallet'])
EOF