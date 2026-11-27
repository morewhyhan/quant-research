import sys
sys.path.insert(0, "/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2")
from E0V1E64_V26_FIXED200 import E0V1E64_V26_FIXED200 as C
print([k.__name__ for k in C.__mro__[:8]])
print("floor", C.stake_floor, "frac", C.stake_fraction, "cap", C.stake_cap_ratio, "guard", C.stake_guard_multiple)
print("has custom_stake_amount:", hasattr(C, "custom_stake_amount"))
