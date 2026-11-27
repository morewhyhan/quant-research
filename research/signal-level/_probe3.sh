echo "ssh banner:"; timeout 8 bash -c 'exec 3<>/dev/tcp/162.211.183.120/22; timeout 5 head -c 40 <&3' 2>/dev/null || echo "(none)"
echo "https direct:"; timeout 10 curl --noproxy '*' -s -m 8 -k -o /dev/null -w "%{http_code}\n" https://162.211.183.120/ || echo "fail"
echo "ping:"; ping -c 2 -W 3 162.211.183.120 | tail -2