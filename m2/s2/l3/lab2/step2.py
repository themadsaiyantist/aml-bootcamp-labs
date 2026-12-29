import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
recent = prices[3:]

try:
    prices *= 1.03
except TypeError as err:
    print("TypeError:", err)

updated = prices.astype(float)  # a float COPY, prices is untouched
updated_recent = updated[3:]
updated *= 1.03
print(updated)
print(updated_recent)
print(recent)
