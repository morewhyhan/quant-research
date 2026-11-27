"""F40_FINAL with a fixed 400 USDT base stake (no equity scaling)."""
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class E0V1E64_V26_F40_FIXED400(E0V1E64_V26_F40_FINAL):
    stake_fraction = 0.0
    stake_floor = 400.0
