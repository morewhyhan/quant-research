docker exec freqtrade ls -la /freqtrade/user_data 2>&1 | head -20
echo ---
docker exec freqtrade ls -la /freqtrade/user_data/*.sqlite 2>&1 | head
