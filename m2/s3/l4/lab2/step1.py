import numpy as np

area = np.array([50.0, 60.0, 80.0, 100.0, 120.0])
rooms = np.array([2.0, 3.0, 3.0, 4.0, 5.0])
price = np.array([198.0, 210.0, 285.0, 332.0, 405.0])

# ones, area, rooms: one row per listing, shape (5, 3)
X = np.column_stack([np.ones(5), area, rooms])
w, ssr, rank, sv = np.linalg.lstsq(X, price)
print(np.round(w, 4))                 # [ 44.1695   3.6407 -16.678 ]
print(rank)                           # 3
print(ssr)                            # [177.93220339]

r = price - X @ w
print(np.isclose(r @ r, ssr[0]))      # True
print(np.allclose(X.T @ r, 0))        # True

w_ne = np.linalg.solve(X.T @ X, X.T @ price)
print(np.allclose(w_ne, w))           # True

listing = np.array([1.0, 90.0, 4.0])  # the 1 meets the intercept
print(np.round(listing @ w, 2))       # 305.12
# -16.678: of two listings with the same area, the one with an extra
# room is predicted 16.678 thousand lower, its rooms being smaller
