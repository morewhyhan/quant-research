#!/bin/bash
tail -6 /mnt/d/crypto-data/bfhist.log 2>/dev/null
echo "---count---"
grep -c "done ok=1" /mnt/d/crypto-data/bfhist.log 2>/dev/null; grep "done ok=" /mnt/d/crypto-data/bfhist.log | tail -2