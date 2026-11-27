import inspect
from freqtrade.resolvers.pairlist_resolver import PairListResolver
print(inspect.getsource(PairListResolver.load_pairlist))
from freqtrade.resolvers import IResolver
print(inspect.getsource(IResolver._load_object)[:1800])
