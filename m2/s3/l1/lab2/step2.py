import numpy as np

p = np.array([1, 2, 2])
for q in (np.array([2, 2, 0]), np.array([2, 1, -2]), np.array([0, -1, -1])):
    dot = p @ q
    cos = dot / (np.sqrt(p @ p) * np.sqrt(q @ q))
    angle = np.degrees(np.arccos(np.clip(cos, -1.0, 1.0)))
    if dot > 0:
        label = "same way"
    elif dot == 0:  # integers, so == is exact here
        label = "perpendicular"
    else:
        label = "apart"
    print(dot, np.round(cos, 3), np.round(angle, 1), label)
