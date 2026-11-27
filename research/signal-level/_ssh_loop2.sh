for i in $(seq 1 120); do
  code=$(timeout 10 bash -c 'exec 3<>/dev/tcp/162.211.183.120/22; timeout 6 head -c 20 <&3' 2>/dev/null | head -c 8)
  if [ -n "$code" ]; then
    out=$(timeout 15 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@162.211.183.120 'echo ALIVE; uptime' 2>&1 | tail -3)
    if echo "$out" | grep -q ALIVE; then echo "BACK $(date -u +%H:%M:%S) banner=$code"; echo "$out"; exit 0; fi
  fi
  sleep 60
done
echo "STILL DOWN after 120 min"