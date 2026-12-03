#!/bin/bash
ls -1 /mnt/d/crypto-data/bt_okxpool_bin/ 2>/dev/null | tr '\n' ' '; echo
for f in /tmp/okxpb_M*.log; do echo "$f $(wc -l < $f)"; done 2>/dev/null | tail -5
tail -3 /tmp/okxpb_M04.log 2>/dev/null
echo "---"; date -u