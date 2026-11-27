"""Production wrapper for the frozen V26 dynamic + recovery research strategy.

The research base intentionally refuses live mode. This wrapper keeps the
strategy logic unchanged and only bypasses that research-only guard; sizing,
entry gate, and recovery exit remain inherited from the frozen V26 class.
"""
from E0V1E64_V26_GATED_DYNAMIC_RECOVERY import E0V1E64_V26_GATED_DYNAMIC_RECOVERY
from E0V1E_v3_equity60_reserve40 import E0V1E_v3_equity60_reserve40


class E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE(E0V1E64_V26_GATED_DYNAMIC_RECOVERY):
    def bot_start(self, **kwargs):
        # Initialize the inherited dynamic sizing state without the research-only
        # live-mode guard in ResearchBase.bot_start().
        return E0V1E_v3_equity60_reserve40.bot_start(self, **kwargs)
