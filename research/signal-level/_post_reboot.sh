set -u
echo "== uptime / load =="; uptime; free -g | head -2; df -h / | tail -1
echo "== containers =="; docker ps --format '{{.Names}}	{{.Status}}	{{.Image}}'
echo "== stake_floor on server =="; grep -n "stake_floor\|stake_cap_ratio\|stake_fraction" /root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE/E0V1E64_V26_FIXED200_LIVE.py | head -5
echo "== bot api =="; docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/show | head -c 300; echo
echo "== balances =="; docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/balance | head -c 400; echo
echo "== open trades =="; docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/status | head -c 400; echo
echo "== whitelist head =="; docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/whitelist | head -c 300; echo