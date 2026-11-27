cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level
PY=/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python
$PY -u dataset.py 2>&1 | tail -4
$PY -u features2.py 2>&1 | tail -3
$PY -u screen.py 2>&1 | tail -12
