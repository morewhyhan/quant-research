"""F40_FINAL with pure proportional sizing (no floor, no cap) at a fixed fraction.

Used to recover each trade's multiplier on the stake so that any other fixed
fraction can be simulated exactly (single position, one trade at a time).
"""
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class E0V1E64_V26_F40_PROP20(E0V1E64_V26_F40_FINAL):
    stake_fraction = 0.20
    stake_floor = 0.0
