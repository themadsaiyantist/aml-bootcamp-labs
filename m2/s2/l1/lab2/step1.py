import numpy as np

rng = np.random.default_rng(2026)
rooms = rng.integers(1, 6, size=6)  # high end 6 is excluded
area_sqm = rng.normal(85, 15, size=6)
age = rng.uniform(0, 50, size=6)
print(rooms)
print(area_sqm)
print(age)

again = np.random.default_rng(2026)
rooms_again = again.integers(1, 6, size=6)
print(np.array_equal(rooms, rooms_again))
rooms_next = rng.integers(1, 6, size=6)
print(np.array_equal(rooms, rooms_next))
# 'again' started its sequence over from seed 2026, so its first
# draw repeats. 'rng' had moved on past three draws, so it did not.
