import inspect
from freqtrade.exchange.exchange import Exchange
src = inspect.getsource(Exchange.__init__)
i = src.find("_ft_has")
print(src[max(0,i-600):i+900])
print("=== get_option ===")
print(inspect.getsource(Exchange.get_option))
