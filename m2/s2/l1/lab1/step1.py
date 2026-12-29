import numpy as np

print(np.__version__)

prices = np.array([310000, 455000, 289000, 520000, 398000])
area_sqm = np.array([72.5, 110.0, 64.0, 135.5, 98.0])
rooms = np.array([3, 4, 2, 5, 4])
year_built = np.array([1998, 2005, "n/a", 2016, 1987])

print("prices", prices.dtype, prices.shape, prices.size)
print("area_sqm", area_sqm.dtype, area_sqm.shape, area_sqm.size)
print("rooms", rooms.dtype, rooms.shape, rooms.size)
print("year_built", year_built.dtype, year_built.shape, year_built.size)
print(year_built)
# year_built is text: its dtype is <U21, a text type, and every
# year prints inside quotes.

try:
    year_built.astype(int)
except ValueError as err:
    print("ValueError:", err)

year_text = np.array(["1998", "2005", "1991", "2016", "1987"])
print(year_text.astype(int))
