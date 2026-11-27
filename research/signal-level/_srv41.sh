docker exec freqtrade grep -n "PairList\|pairlist" /freqtrade/freqtrade/configuration/config_schema.py | head -30
echo "=== search OneOf list ==="
docker exec freqtrade grep -rn "all_pairlists\|AvailablePairlists\|known_pairlists" /freqtrade/freqtrade/ | head -10