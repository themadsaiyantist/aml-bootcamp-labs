import numpy as np

FEATURES = ["area_sqm", "rooms", "age"]
records = [
    {"rooms": 4, "area_sqm": 120, "age": 5},
    {"age": 40, "rooms": 2, "area_sqm": 55},
    {"area_sqm": 95, "age": 12, "rooms": 3},
]

# one comprehension per record, names in FEATURES order
vectors = [np.array([r[n] for n in FEATURES]) for r in records]
for v in vectors:
    print(v)

# the age, 40, lands in the area slot and the area, 55, in the age slot
print(np.array(list(records[1].values())))
