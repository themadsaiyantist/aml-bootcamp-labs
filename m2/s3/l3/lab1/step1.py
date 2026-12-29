import numpy as np

p = np.array([70, 3, 10])                  # area_sqm, rooms, age
q = np.array([72, 4, 12])

print(np.sqrt(((p - q) ** 2).sum()))       # 3.0
print(np.sqrt((p - q) @ (p - q)))          # 3.0
print(np.linalg.norm(p - q))               # 3.0
print(np.linalg.norm(q - p))               # 3.0
print(np.linalg.norm(p - q, ord=1))        # 5.0

unit = (p - q) / np.linalg.norm(p - q)
print(np.round(unit, 3))                   # [-0.667 -0.333 -0.667]
print(np.round(np.linalg.norm(unit), 10))  # 1.0
