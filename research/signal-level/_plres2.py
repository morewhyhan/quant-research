import inspect
from freqtrade.resolvers.pairlist_resolver import PairListResolver
print(inspect.getsource(PairListResolver)[:1500])
print("=== IResolver load_object / _search_paths ===")
from freqtrade.resolvers.iresolver import IResolver
print(inspect.getsource(IResolver.load_object))
