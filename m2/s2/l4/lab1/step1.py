import numpy as np

est5 = np.array([[280, 255, 300],
                 [350, 310, 372],
                 [199, 180, 215],
                 [460, 400, 480],
                 [315, 290, 330]])
offset = np.array([10, -20, 15])
price5 = np.array([276, 340, 205, 450, 318])

corrected = est5 - offset          # expect (5, 3), per source
err = est5 - price5.reshape(5, 1)  # expect (5, 3), per listing
print(corrected)
print(err)
print(corrected.shape, err.shape)
# Fourth listing: the tax office misses by the most, 50 below.

try:
    est5 - price5
except ValueError as e:
    print(e)
