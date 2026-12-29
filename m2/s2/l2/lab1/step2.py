import numpy as np

rows = [[72.5, 3, 26], [110.0, 4, 19], [64.0, 2, 49],
        [135.5, 5, 8], [98.0, 4, 33], [58.5, 2, 61]]

X = np.array(rows)
rooms_col = X[:, 1]                    # a slice: a view of X
rooms_col[0] = 10
print(X[0])                            # [72.5 10.  26. ]
print(np.shares_memory(X, rooms_col))  # True

X = np.array(rows)                     # rebuilt from the list
rooms_col = X[:, 1].copy()             # memory of its own
rooms_col[0] = 10
print(X[0])                            # [72.5  3.  26. ]
print(np.shares_memory(X, rooms_col))  # False
