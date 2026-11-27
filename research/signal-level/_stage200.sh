set -e
SRC=/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2
STG=/tmp/deploy_fixed200; rm -rf $STG; mkdir -p $STG
cd $SRC
for f in crypto_only_common.py stake_cap_common.py E0V1E64_V26_F40_FINAL.py range_position_common.py \
  E0V1E64_V26_F40_CD6_V25B.py E0V1E64_V26_F40_CD6_V25.py vol_scale_common.py E0V1E64_V26_F40_CD6.py \
  E0V1E64_V26_FLOOR40_RECOVERY.py frac_common.py E0V1E64_V26_GATED_FIXED_RECOVERY.py v26_2x2_common.py \
  E0V1E64_V9.py E0V1E64_V5.py research_common.py E0V1E_v3_equity60_reserve40.py E0V1E_v3.py \
  E0V1E64_V26_FIXED200.py; do cp "$f" $STG/; done
cp live-fixed200/E0V1E64_V26_FIXED200_LIVE.py live-fixed200/E0V1E64_V26_FIXED200_LIVE.json $STG/
cd $STG
PYTHONPATH=$STG /mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python -c "
import E0V1E64_V26_FIXED200_LIVE as m
s=m.E0V1E64_V26_FIXED200_LIVE
print('import OK', s.__name__, 'floor', s.stake_floor, 'cap', s.stake_cap_ratio, 'guard', s.stake_guard_multiple)
"
{ echo "E0V1E64_V26_FIXED200_LIVE  deployed 2026-11-27"; echo "locked spec: fixed 20% of starting capital = 42.0 USDT on a 209.53 USDT account";
  echo "record: research/fixed-stake-20/report.md"; echo "--- files + sha256 ---"; sha256sum *.py *.json; } > DEPLOYMENT_MANIFEST.txt
ls $STG | wc -l
cd /tmp && tar czf /tmp/fixed200.tgz -C $STG . && ls -la /tmp/fixed200.tgz