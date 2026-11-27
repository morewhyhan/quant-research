#!/bin/bash
C=/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private
for f in $C/cfg_fx*.json; do
  b=$(basename $f); n=${b/cfg_fx/cfg_200}
  sed 's/E0V1E64_V26_F40_FIXED400/E0V1E64_V26_FIXED200/' $f > $C/$n
done
ls $C/cfg_200*.json | wc -l
grep -h '"strategy"' $C/cfg_20025_M01.json $C/cfg_20026_M11.json
