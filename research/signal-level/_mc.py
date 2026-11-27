import numpy as np
rng = np.random.default_rng(11)
sim = rng.normal(0.541, 3.88, (400000, 54)).sum(1)
print("P(sum54 <= -16.02) = %.4f" % (sim <= -16.02).mean())
print("5%% worst = %.1f%%   1%% worst = %.1f%%" % (np.percentile(sim, 5), np.percentile(sim, 1)))
print("P(losing 54) = %.3f" % (sim < 0).mean())
