import numpy as np

values = [88.0, 3, 31, 142.5, 5, 6, 59.5, 2, 44, 101.0, 4, 17]
table = np.array(values).reshape(-1, 3)  # 12 / 3 = 4 rows
print(table)
print(table.shape)
print(table.ravel().shape)
