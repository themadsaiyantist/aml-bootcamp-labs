import numpy as np

w = np.array([2500, 10000, -1500])  # area_sqm, rooms, age
x = np.array([120, 4, 5])           # the first listing

print(np.dot(w, x))                 # 332500
print(w @ x)                        # 332500
print((w * x).sum())                # 332500
# the three terms of the dot product, not yet added
print(w * x)                        # [300000  40000  -7500]

try:
    print(w[:2] @ x)                # two weights against three features
except ValueError as err:
    print(err)
