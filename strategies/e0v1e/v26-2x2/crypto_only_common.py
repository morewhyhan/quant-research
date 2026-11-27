"""Reject pairs that are not plain crypto perps on OKX.

OKX lists tokenized stocks / indices as SWAP instruments too (instCategory "3"),
e.g. SAMSUNG-USDT-SWAP, TQQQ-USDT-SWAP.  They gap outside US market hours and
were never part of the research universe, so they are refused at entry even if
the volume pairlist ranks them in the top N.
"""
import logging

logger = logging.getLogger(__name__)


class CryptoOnlyMixin:
    def _is_crypto_perp(self, pair: str) -> bool:
        try:
            m = self.dp.market(pair)
        except Exception:
            return True
        if not m:
            return True
        cat = (m.get("info") or {}).get("instCategory")
        if cat is None:
            return True
        return str(cat) == "1"

    def confirm_trade_entry(self, pair, order_type, amount, rate, time_in_force,
                            current_time, entry_tag, side, **kwargs):
        ok = super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                         current_time, entry_tag, side, **kwargs)
        if not ok:
            return False
        if not self._is_crypto_perp(pair):
            logger.info("Refusing non-crypto instrument %s", pair)
            return False
        return True
