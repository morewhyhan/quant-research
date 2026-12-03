#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git add -A research/universality/report.md research/README.md
git -c user.name="research" -c user.email="research@local" commit -q -m "research: universality plan (batches by prior-year turnover) + funding-rate failure record" 
git log --oneline -1
git push -q origin main && echo PUSHED