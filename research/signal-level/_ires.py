import inspect
import freqtrade.resolvers.iresolver as r
src = inspect.getsource(r)
i = src.find("def _get_valid_object")
print(src[:2000])
