#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
du -sh research/github-quant-graph/data research/github-quant-graph/readmes 2>/dev/null
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | tail -4