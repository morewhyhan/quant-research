import inspect, re
import freqtrade.configuration.config_schema as cs
src=inspect.getsource(cs)
i=src.find("pairlist")
print(src[max(0,i-1500):i+2500])
