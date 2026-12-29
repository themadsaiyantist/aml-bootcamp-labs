import numpy as np

x = np.array([120, 4, 5])
y = 3 * x

cos = (x @ y) / (np.sqrt(x @ x) * np.sqrt(y @ y))
print(cos)                   # 1.0000000000000002
print(cos == 1.0)            # False
print(np.isclose(cos, 1.0))  # True
