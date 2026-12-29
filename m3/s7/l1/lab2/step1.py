import numpy as np
from scipy import stats
from held_out_errors import errors

forest, boosting = errors["forest"], errors["boosting"]
gain = forest - boosting                     # above 0: boosting closer
print(round(gain.mean()), (gain > 0).sum())  # 1028 313
rng = np.random.default_rng(42)
picks = rng.integers(0, 600, size=(2000, 600))
for values in [gain, forest, boosting]:
    resampled = values[picks].mean(axis=1)
    print(np.percentile(resampled, [2.5, 97.5]).round())
flips = np.random.default_rng(42)
signs = flips.choice([-1, 1], size=(10_000, 600))
null_gains = (signs * gain).mean(axis=1)
p_flip = (np.abs(null_gains) >= abs(gain.mean())).mean()
print(round(p_flip, 3))                      # 0.386
# 0.382
print(round(stats.ttest_rel(forest, boosting).pvalue, 3))
centered = gain - gain.mean()
tests = np.random.default_rng(42)
for m in [1, 5, 20, 50]:
    any_below = 0
    for _ in range(1000):
        rows = tests.integers(0, 600, size=(m, 600))
        p = stats.ttest_1samp(centered[rows], 0, axis=1).pvalue
        any_below += (p < 0.05).any()
    print(m, any_below / 1000, round(1 - 0.95 ** m, 3))
# Boosting priced 313 of the 600 listings closer, and its gain of
# 1,028 has a paired interval from -1,150 to 3,307 and a p of 0.382:
# these listings cannot tell the forest from boosting, and the report
# says that, never that the two are equally good.
