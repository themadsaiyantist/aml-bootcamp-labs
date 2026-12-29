import numpy as np

rooms = np.array([2.0, 3.0, 3.0, 4.0, 5.0])
price = np.array([198.0, 210.0, 285.0, 332.0, 405.0])

k = (price @ rooms) / (rooms @ rooms)  # 5234 / 63, a price per room
print(np.round(k, 2))                  # 83.08
print(np.round(k * rooms, 2))          # [166.16 249.24 249.24 332.32 415.4 ]

r = price - k * rooms
print(r @ rooms == 0)                  # False
print(np.isclose(r @ rooms, 0))        # True
# r @ rooms is 2.2737367544323206e-13: 5234 / 63 has no exact float,
# so the residual misses the right angle by rounding, and only == minds

for trial in [k - 10, k, k + 10]:
    gap = np.linalg.norm(price - trial * rooms)
    print(np.round(trial, 2), np.round(gap, 2))
