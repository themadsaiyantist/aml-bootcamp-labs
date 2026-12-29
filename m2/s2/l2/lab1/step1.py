import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
X = np.array([
    [72.5, 3, 26],
    [110.0, 4, 19],
    [64.0, 2, 49],
    [135.5, 5, 8],
    [98.0, 4, 33],
    [58.5, 2, 61],
])

print(prices[-1])
print(prices[:3])
print(X[:, 1])
print(X[2:4, 0:2])  # rows 2-3, columns 0-1

test_rows = [0, 5]
print(X[test_rows])
print(prices[test_rows])
