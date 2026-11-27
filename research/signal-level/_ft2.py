import inspect
from freqtrade.exchange.exchange import Exchange
print(inspect.getsource(Exchange.build_ft_has))
from freqtrade.plugins.pairlist.VolumePairList import VolumePairList
src=inspect.getsource(VolumePairList.gen_pairlist)
print(src[:2600])
