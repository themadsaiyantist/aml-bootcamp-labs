import numpy as np

w = np.array([2500, 10000, -1500])  # area_sqm, rooms, age
b = 50000
vectors = [np.array([120, 4, 5]), np.array([55, 2, 40]), np.array([95, 3, 12])]

for x in vectors:
    print(w @ x + b)

x = vectors[2]
one_more_room = x + np.array([0, 1, 0])
print(w @ one_more_room + b - (w @ x + b))
