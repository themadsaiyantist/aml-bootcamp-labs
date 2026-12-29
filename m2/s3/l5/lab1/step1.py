import numpy as np

area = np.array([50.0, 60.0, 80.0, 100.0, 120.0])
bedrooms = np.array([1.0, 2.0, 2.0, 3.0, 3.0])
other_rooms = np.array([1.0, 1.0, 1.0, 1.0, 2.0])
rooms = bedrooms + other_rooms            # [2. 3. 3. 4. 5.], 2.3.4's rooms
X = np.column_stack([np.ones(5), area, bedrooms, other_rooms, rooms])
print(X.shape, np.linalg.matrix_rank(X))  # (5, 5) 4
# False
print(np.linalg.matrix_rank(X) == X.shape[1])

# bedrooms + other_rooms - rooms, nothing from ones or area
v = np.array([0.0, 0.0, 1.0, 1.0, -1.0])
print(X @ v)                              # [0. 0. 0. 0. 0.]

X_red = X[:, :4]                          # ones, area, bedrooms, other_rooms
# (5, 4) 4
print(X_red.shape, np.linalg.matrix_rank(X_red))
# True
print(np.linalg.matrix_rank(X_red) == X_red.shape[1])

top3 = X_red[:3]
# (3, 4) 3
print(top3.shape, np.linalg.matrix_rank(top3))
# three rows hold at most three independent directions, so one of the
# four columns is a combination of the others on these rows
