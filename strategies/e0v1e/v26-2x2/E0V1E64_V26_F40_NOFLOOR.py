"""Final candidate B: no floor, always 40% of equity (capped at 60%)."""
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL
from stake_cap_common import StakeCapMixin


class E0V1E64_V26_F40_NOFLOOR(StakeCapMixin, E0V1E64_V26_F40_FINAL):
    stake_fraction = 0.40
    stake_floor = 0.0
    stake_cap_ratio = 0.60
