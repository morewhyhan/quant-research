"""F40 with the long branch switched off: the short-only control.

The live bot only ever traded shorts, so a short-only build is the fair control
for testing short-side entry gates.
"""

from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class E0V1E64_V26_F40_SO(E0V1E64_V26_F40_FINAL):
    def populate_entry_trend(self, dataframe, metadata):
        dataframe = super().populate_entry_trend(dataframe, metadata)
        dataframe["enter_long"] = 0
        return dataframe
