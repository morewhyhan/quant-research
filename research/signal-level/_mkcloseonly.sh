cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/livestrat
cp E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE.json E0V1E64_V26_V3_CLOSEONLY.json
ls *.json
sed -i 's/\r$//' E0V1E64_V26_V3_CLOSEONLY.py
head -3 E0V1E64_V26_V3_CLOSEONLY.py
