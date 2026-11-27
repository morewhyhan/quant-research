"""Cap the final stake at a fraction of equity (no-floor sizing study)."""


class StakeCapMixin:
    """Hard cap on a single trade's stake, applied after all multipliers."""

    stake_cap_ratio = 0.60

    def custom_stake_amount(
        self, pair, current_time, current_rate, proposed_stake, min_stake,
        max_stake, leverage, entry_tag, side, **kwargs
    ):
        stake = super().custom_stake_amount(
            pair, current_time, current_rate, proposed_stake, min_stake,
            max_stake, leverage, entry_tag, side, **kwargs
        )
        equity = self.wallets.get_total_stake_amount() if self.wallets else max_stake
        stake = min(stake, equity * self.stake_cap_ratio, max_stake)
        if min_stake is not None:
            stake = max(stake, min_stake)
        return stake
