for p in 22 12345 9999; do
  timeout 6 bash -c "</dev/tcp/162.211.183.120/$p" 2>/dev/null && echo "srv:$p open" || echo "srv:$p closed"
done
timeout 6 bash -c "</dev/tcp/1.1.1.1/53" 2>/dev/null && echo "1.1.1.1:53 open" || echo "1.1.1.1:53 closed"
timeout 6 bash -c "</dev/tcp/8.8.8.8/443" 2>/dev/null && echo "8.8.8.8:443 open" || echo "8.8.8.8:443 closed"
traceroute -n -m 8 -w 2 162.211.183.120 2>/dev/null | tail -8 || echo "(no traceroute)"