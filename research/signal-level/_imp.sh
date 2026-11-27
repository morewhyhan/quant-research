#!/bin/bash
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/live-replica
/mnt/c/Users/why/Desktop/ft_userdata/.venv/bin/python -B -c "
import E0V1E64_V26_F40SCALED_LIVE as m
c = m.E0V1E64_V26_F40SCALED_LIVE
print('class ok:', c.__name__, 'floor', c.stake_floor, 'frac', c.stake_fraction, 'cap', c.stake_cap_ratio, 'div', c.recovery_divisor)
print('mro:', [x.__name__ for x in c.__mro__][:6])
"