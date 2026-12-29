import numpy as np

days_on_market = np.array([12, 0, 45, 3, 0, 30])

logged = np.log(days_on_market)
print(logged)
print((~np.isfinite(logged)).sum())  # how many are NOT finite

safe = np.log1p(days_on_market)
print(safe)
print((~np.isfinite(safe)).sum())
