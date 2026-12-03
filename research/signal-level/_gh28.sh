#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
../.venv/bin/python -B -m unittest discover -s tests 2>&1 | grep -A 12 "FAIL:"