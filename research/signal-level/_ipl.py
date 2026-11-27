import inspect
from freqtrade.plugins.pairlist.IPairList import IPairList
print([m for m in dir(IPairList) if not m.startswith("__")])
print(inspect.signature(IPairList.__init__))
print(inspect.getsource(IPairList.verify_blacklist))
from freqtrade.exchange.exchange import Exchange
print(inspect.signature(Exchange.refresh_ohlcv_with_cache))
print(inspect.getsource(Exchange.refresh_ohlcv_with_cache)[:1500])
