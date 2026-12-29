import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
rooms = np.array([3, 4, 2, 5, 4, 2])
age = np.array([26, 19, 49, -1, 33, 61])

expensive = prices > 400000
print(expensive.sum())   # the count
print(expensive.mean())  # the share

print(prices[(rooms >= 4) & (age < 30)])
print(prices[(prices < 280000) | (age > 50)])

age[age < 0] = 0         # writes into 'age' itself
print(age)

# the repaired 0 counts as new
print(np.where(age < 20, "new", "established"))
print(np.where(prices > 400000))
