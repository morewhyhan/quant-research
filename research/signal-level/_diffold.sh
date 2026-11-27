set -e
rm -rf /tmp/srv_old; mkdir -p /tmp/srv_old
scp -o StrictHostKeyChecking=no -r "root@162.211.183.120:/root/ft_userdata/my-strategies/_archive_20261127_205448/E0V1E64_V26_F40SCALED_LIVE/*" /tmp/srv_old/ >/dev/null
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2
for f in E0V1E_v3.py E0V1E_v3_equity60_reserve40.py research_common.py E0V1E64_V5.py E0V1E64_V9.py v26_2x2_common.py frac_common.py vol_scale_common.py range_position_common.py; do
  if diff -q "$f" "/tmp/srv_old/$f" >/dev/null 2>&1; then echo "SAME  $f"; else echo "DIFF  $f"; fi
done
echo "--- diff v26_2x2_common ---"
diff /tmp/srv_old/v26_2x2_common.py v26_2x2_common.py | head -30