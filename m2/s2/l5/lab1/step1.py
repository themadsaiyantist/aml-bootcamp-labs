import numpy as np

price7 = np.array([305, 248, 410, 200, 265, 342, 289])
print(price7.sum(), price7.mean(), np.median(price7))
print(np.percentile(price7, [25, 75]), price7.std())
print(price7.argmin(), price7[price7.argmin()])

est5 = np.array([[280, 255, 300],
                 [350, 310, 372],
                 [199, 180, 215],
                 [460, 400, 480],
                 [315, 290, 330]])
per_source = est5.mean(axis=0)   # expect (3,)
per_listing = est5.mean(axis=1)  # expect (5,)
print(per_source)
print(per_listing)
top = per_listing.argmax()
print(top, est5[top])
