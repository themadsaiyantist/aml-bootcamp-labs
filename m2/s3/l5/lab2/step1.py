import numpy as np

area = np.array([50.0, 60.0, 80.0, 100.0, 120.0])
bedrooms = np.array([1.0, 2.0, 2.0, 3.0, 3.0])
other_rooms = np.array([1.0, 1.0, 1.0, 1.0, 2.0])
rooms = bedrooms + other_rooms
price = np.array([198.0, 210.0, 285.0, 332.0, 405.0])
X = np.column_stack([np.ones(5), area, bedrooms, other_rooms, rooms])
X_red = X[:, :4]

w, ssr, rank, sv = np.linalg.lstsq(X, price)
print(rank, ssr)                          # 4 []
w_red, ssr_red, rank_red, sv_red = np.linalg.lstsq(X_red, price)
print(np.round(w, 4))                     # [ 40.5      3.7222 -16.7037   7.3519  -9.3519]
print(np.round(w_red, 4))                 # [ 40.5      3.7222 -26.0556  -2.    ]
print(np.allclose(X @ w, X_red @ w_red))  # True

try:
    w_solve = np.linalg.solve(X.T @ X, X.T @ price)
    print("solve returned weights")       # solve returned weights
    # True
    print(np.allclose(X @ w_solve, X_red @ w_red))
    print(np.allclose(w_solve, w))        # False
except np.linalg.LinAlgError as err:
    print("solve raised:", err)

print(f"{np.linalg.cond(X_red):.4e}")     # 4.7130e+02
# report w_red: one meaning per column, and no rounding accident
# or choice of shortest vector behind any of its four numbers
