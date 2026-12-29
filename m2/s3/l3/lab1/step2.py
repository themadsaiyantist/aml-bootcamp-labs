import numpy as np

Z = np.array([[1, 2, 2], [0, 0, 0], [-2, 1, 2], [3, 0, -4]])

print(np.linalg.norm(Z, axis=1))  # [3. 0. 3. 5.]
# the whole table as one long vector: no listing's distance
print(np.linalg.norm(Z))          # 6.557438524302
