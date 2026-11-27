env | grep -i proxy || echo "no proxy env"
for p in 22 443 8080; do
  timeout 6 bash -c "</dev/tcp/162.211.183.120/$p" 2>/dev/null && echo "port $p open" || echo "port $p closed"
done
echo "--- direct banner grab on 22 ---"
timeout 8 bash -c 'exec 3<>/dev/tcp/162.211.183.120/22; head -c 60 <&3' || echo "(no banner)"