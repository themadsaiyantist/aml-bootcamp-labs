import numpy as np

FEATURES = ["area_sqm", "rooms", "age"]
records = [
    {"rooms": 4, "area_sqm": 120, "age": 5},
    {"age": 40, "rooms": 2, "area_sqm": 55},
    {"area_sqm": 95, "age": 12, "rooms": 3},
    {"rooms": 3, "age": 20, "area_sqm": 80},
    {"area_sqm": 70, "rooms": 2, "age": 8},
]

# one inner list per record, in FEATURES order
X = np.array([[r[n] for n in FEATURES] for r in records])
print(X)
print(X.shape)                   # (5, 3)
print(X[:, 1])                   # [4 2 3 3 2]
print(X.T.shape)                 # (3, 5)
print(np.shares_memory(X, X.T))  # True
# continuing the script above
w = np.array([2500, 10000, -1500])
b = 50000

# expected: (5, 3) @ (3,) gives (5,), one price per listing
preds = X @ w + b
print(preds)        # [382500 147500 299500 250000 233000]
print(preds.shape)  # (5,)

loop = np.array([row @ w + b for row in X])
print(loop)         # [382500 147500 299500 250000 233000]
# continuing Solution 1's script
w_c = np.array([2000, 15000, -500])
w_d = np.array([3500, 0, -2000])
W = np.array([w_c, w_d]).T       # (3, 2), one column per model
biases = np.array([60000, 30000])

table = X @ W + biases
print(table)
print(table.shape)               # (5, 2)
print(np.argmax(table, axis=1))  # [1 0 1 1 1]
# continuing the script above
try:
    print(X @ np.array([w_c, w_d]))  # (5, 3) @ (2, 3)
except ValueError as err:
    print(err)
# continuing the script above
print((X * w_c).shape)        # (5, 3)
print((X * w_c).sum(axis=1))  # [297500 120000 229000 195000 166000]
print(X @ w_c)                # [297500 120000 229000 195000 166000]
