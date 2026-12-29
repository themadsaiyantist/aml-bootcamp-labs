import numpy as np

pm = np.array([276, 340, np.nan, 450, 318, np.nan, 289])
print(np.isnan(pm).sum(), pm.mean(), np.nanmean(pm))
known = pm[~np.isnan(pm)]  # Lesson 2.2.2's mask, negated
print(known.std(), known.std(ddof=1))
