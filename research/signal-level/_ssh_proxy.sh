which nc ncat socat 2>/dev/null; echo "---"
# try ssh through the local HTTP proxy (different egress IP possibly)
timeout 25 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=15 -o ProxyCommand='nc -X connect -x 127.0.0.1:10810 %h %p' root@162.211.183.120 'echo ALIVE-VIA-PROXY; uptime' 2>&1 | tail -5