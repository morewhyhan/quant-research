set -e
SRC=/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2
DST=/tmp/closure; rm -rf $DST; mkdir -p $DST
cd $SRC
for f in crypto_only_common.py stake_cap_common.py E0V1E64_V26_F40_FINAL.py range_position_common.py \
  E0V1E64_V26_F40_CD6_V25B.py E0V1E64_V26_F40_CD6_V25.py vol_scale_common.py E0V1E64_V26_F40_CD6.py \
  E0V1E64_V26_FLOOR40_RECOVERY.py frac_common.py E0V1E64_V26_GATED_FIXED_RECOVERY.py v26_2x2_common.py \
  E0V1E64_V9.py E0V1E64_V5.py research_common.py E0V1E_v3_equity60_reserve40.py E0V1E_v3.py E0V1E64_V26_FIXED200.py; do
  cp "$f" $DST/
done
cd $DST
PYTHONPATH=$DST /mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python -c "
import E0V1E64_V26_FIXED200 as m
s=m.E0V1E64_V26_FIXED200
print('OK class', s.__name__, 'floor', s.stake_floor, 'frac', s.stake_fraction, 'cap', s.stake_cap_ratio)
print('mro', [c.__name__ for c in s.__mro__][:9])
"
ls $DST | wc -l