#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
git show --stat --oneline HEAD | head -30
echo ---; git status --porcelain | head -5