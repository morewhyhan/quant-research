import importlib.util, json, os, sys
spec = importlib.util.spec_from_file_location("pl", "pipeline.py")
pl = importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
tests = [("freqtrade/freqtrade-strategies",5697),("davidzr/freqtrade-strategies",566),("iterativv/NostalgiaForInfinity",3555),("freqtrade/freqtrade",57564),("keithorange/HUGE_FreqTrade_Strategy_Collection",59)]
for fn, st in tests:
    r = pl.one((fn, st, 1, 0))
    print("%-46s npy=%-4s strat=%-4s frag=%-4s fact=%-3s bt=%-2s readme=%s err=%s ms=%s" % (fn, r.get("npy"), len(r.get("strats") or []), len(r.get("frags") or []), len(r.get("facts") or []), len(r.get("bt") or []), r.get("readme"), r.get("err"), r.get("ms")))
