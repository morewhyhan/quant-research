import inspect
import freqtrade.resolvers.pairlist_resolver as m
src = inspect.getsource(m)
print(src[:1500])
import freqtrade.plugins.pairlistmanager as pm
print("--- available pairlist handlers ---")
print([k for k in dir(pm) if k.endswith("List")])
