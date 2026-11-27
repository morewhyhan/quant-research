from freqtrade.exchange.okx import Okx
h=Okx._ft_has
print({k:h.get(k) for k in ("ohlcv_volume_currency","ohlcv_candle_limit","trades_has_history","funding_fee_timeframe") if k in h})
print("all keys:", sorted(h.keys()))
print("ohlcv_volume_currency =", h.get("ohlcv_volume_currency"))
