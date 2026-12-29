import numpy as np

X5 = np.array([[110, 4, 18],
               [ 58, 2, 35],
               [205, 6,  3],
               [ 76, 3, 52],
               [ 40, 1, 90]])
lo = np.array([20, 1, 0])
hi = np.array([220, 6, 100])

print((X5 - lo) / (hi - lo))
one = np.array([230, 5, 8])
print((one - lo) / (hi - lo))
# 230 square meters is past the 220 limit, so area scales to 1.05.
# Nothing warned: the shapes paired, and the rule checks nothing else.
