import numpy as np

L = np.array([[96, 5], [110, 2], [130, 3], [75, 2], [102, 6], [90, 3]])
query = np.array([100, 2])

dist = np.linalg.norm(L - query, axis=1)
print(np.round(dist, 2))      # [ 5.   10.   30.02 25.    4.47 10.05]
print(L[np.argmin(dist)])     # [102   6]

D = np.linalg.norm(L[:, np.newaxis, :] - L[np.newaxis, :, :], axis=2)
print(np.round(D, 1))
# times the identity keeps only the diagonal
print((D * np.eye(6)).sum())  # 0.0
print(np.abs(D - D.T).max())  # 0.0
# continuing the script above
mu = L.mean(axis=0)
sd = L.std(axis=0)
dist_z = np.linalg.norm((L - mu) / sd - (query - mu) / sd, axis=1)
print(np.round(dist_z, 2))   # [2.01 0.59 1.88 1.47 2.67 0.89]
print(L[np.argmin(dist_z)])  # [110   2]
# Unscaled, the 6-room listing won by being 2 sqm away: its 4-room gap
# counted like 4 sqm. Scaled, one standard deviation is 1.5 rooms but
# 17 sqm, so a room gap counts about 11 times a sqm gap.
