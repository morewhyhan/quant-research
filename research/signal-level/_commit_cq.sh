#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | tail -4
git add -A && git -c user.name=research -c user.email=research@local commit -q -m "research: coin quality screening study (13 features, buckets, pool width)" && git push -q origin main && echo PUSHED