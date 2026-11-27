import inspect
from freqtrade.plugins.pairlist.VolumePairList import VolumePairList
src=inspect.getsource(VolumePairList)
import re
for m in re.finditer(r".*_use_range.*", src): print(m.group(0).strip())
print("=== full_needed ===")
print(inspect.getsource(VolumePairList.full_ticker_list))
print(inspect.getsource(VolumePairList.full_candle_list)[:1200])
