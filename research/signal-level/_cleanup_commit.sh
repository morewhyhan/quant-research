#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A
git -c user.email=morewhyhan@users.noreply.github.com -c user.name=morewhyhan commit -q -m "remove GitHub strategy crawl from research repo (moved to quant-strategy-collection)"
GIT_SSH_COMMAND="ssh -o StrictHostKeyChecking=no" git push -q origin main
git log --oneline -1
git show --stat --oneline HEAD | tail -3
du -sh .
echo "=== sync collection ==="
C=/mnt/c/Users/why/Desktop/ft_userdata/quant-strategy-collection
mkdir -p "$C/docs" "$C/tools"
B=https://raw.githubusercontent.com/morewhyhan/quant-strategy-collection/main
for f in README.md docs/INVENTORY.md tools/entries.json tools/pipeline.py tools/build_md.py tools/build_collection.py; do
  curl -sSfL "$B/$f" -o "$C/$f" && echo "ok $f"
done
ls -lh "$C/tools" "$C/docs" | tail -8
