cd /mnt/c/Users/why/Desktop/ft_userdata/user_data/data
for d in okx_2026_pool okx_2026_pool_live okx_2026_full; do echo "== $d"; ls $d/futures 2>/dev/null | head -3; ls $d/futures 2>/dev/null | wc -l; done
echo "--- union check"
ls okx_2026_pool/futures | sed 's/_USDT.*//' | sort -u > /tmp/a.txt
ls okx_2026_pool_live/futures | sed 's/_USDT.*//' | sort -u > /tmp/b.txt
ls okx_2026_full/futures | sed 's/_USDT.*//' | sort -u > /tmp/c.txt
wc -l /tmp/a.txt /tmp/b.txt /tmp/c.txt
cat /tmp/a.txt /tmp/b.txt /tmp/c.txt | sort -u | wc -l
echo "sample files"; ls okx_2026_pool_live/futures | head -4; ls -la okx_2026_pool_live/futures/BTC_USDT_USDT-5m-futures.feather 2>/dev/null