import numpy as np

X5 = np.array([[110, 4, 18],
               [ 58, 2, 35],
               [205, 6,  3],
               [ 76, 3, 52],
               [ 40, 1, 90]])
Z5 = (X5 - X5.mean(axis=0)) / X5.std(axis=0)
print(np.round(Z5, 3))
print(np.round(Z5.mean(axis=0), 3), np.round(Z5.std(axis=0), 3))

est5 = np.array([[280, 255, 300],
                 [350, 310, 372],
                 [199, 180, 215],
                 [460, 400, 480],
                 [315, 290, 330]])
centered = est5 - est5.mean(axis=1, keepdims=True)
print(np.round(centered.mean(axis=1), 3))
