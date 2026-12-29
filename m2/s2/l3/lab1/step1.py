import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
area_sqm = np.array([72.5, 110.0, 64.0, 135.5, 98.0, 58.5])
year_built = np.array([2000, 2007, 1977, 2018, 1993, 1965])
predicted = np.array([300000, 470000, 280000, 500000, 410000, 270000])

looped = []
for price, area in zip(prices, area_sqm):
    looped.append(price / area)
vectorized = prices / area_sqm
print(np.array_equal(np.array(looped), vectorized))
print(np.round(vectorized))

age = 2026 - year_built
decade = year_built // 10 * 10  # drop the last digit, put a 0 back
print(age)
print(decade)

errors = predicted - prices
print(np.abs(errors))
print(errors ** 2)
print(np.clip(prices, 280000, 500000))
