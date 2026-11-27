#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata
.venv/bin/python - <<'EOF'
import freqtrade, inspect
print("freqtrade", freqtrade.__version__)
from freqtrade.strategy import IStrategy
names = [n for n in dir(IStrategy) if "confirm" in n or "entry" in n]
print(names)
for n in ("confirm_trade_entry","confirm_entry"):
    if hasattr(IStrategy, n):
        print(n, inspect.signature(getattr(IStrategy, n)))
EOF
grep -rn "confirm_trade_entry\|confirm_entry" /mnt/c/Users/why/Desktop/ft_userdata/.venv/lib/python3.12/site-packages/freqtrade/freqtradebot.py | head -20