import numpy as np

area_sqm = [72.5, 110.0, 64.0, 135.5, 98.0]
rooms = [3, 4, 2, 5, 4]
age = [28, 21, 35, 10, 39]

# zip pairs the i-th area, room count and age into one row
features = np.array(list(zip(area_sqm, rooms, age)))
print(features)
print(features.shape, features.ndim, features.size, len(features))
print(features.dtype)
# One dtype covers the table, and the areas need float64, so
# the room counts and ages are stored, and printed, as floats.
