import numpy as np

M = np.array([[5, 2], [2, 2]])
for v in ([2, 1], [1, -2], [1, 1], [-4, -2]):
    v = np.array(v)
    print(v, M @ v)
first, second = np.array([2, 1]), np.array([1, -2])
print(first @ second)  # 0

# [2, 1] and [-4, -2] come back 6 times themselves, eigenvalue 6, and
# [1, -2] comes back as itself, eigenvalue 1. [1, 1] comes back as
# [7, 4], 7 times one entry and 4 times the other: no eigenvector.
