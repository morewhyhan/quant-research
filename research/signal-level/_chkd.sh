ls /mnt/d/crypto-data/union_m/ 2>/dev/null
for d in /mnt/d/crypto-data/union_m/*/; do echo -n "$d "; ls $d/futures 2>/dev/null | wc -l; done
echo "--- pools"
python3 - <<'EOF'
import json
p=json.load(open('/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/month_pools.json'))
print(list(p.keys()))
EOF