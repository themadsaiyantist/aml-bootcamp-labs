import numpy as np

pred = np.array([[290], [345], [210], [455], [300]])
price5 = np.array([276, 340, 205, 450, 318])

wrong = pred - price5
print(wrong.shape, wrong.mean())  # (5, 5) 2.2
# 25 = every one of 5 predictions against every one of 5 prices.

flat = pred.ravel() - price5      # both (5,)
print(flat, flat.shape)           # [ 14   5   5   5 -18] (5,)
cols = pred - price5[:, np.newaxis]
print(cols.shape)                 # (5, 1)
assert flat.shape == price5.shape
