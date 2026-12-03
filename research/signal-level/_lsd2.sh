#!/bin/bash
ls -1 /mnt/d/crypto-data/sigval | head; echo ---
for f in /mnt/d/crypto-data/sigval/*; do [ -f "$f" ] && echo "$f $(du -h $f | cut -f1)"; done | head -20