# Build the list literal with six floats in a fixed order.
feature_vector = [0.5, 0.2, 0.9, 0.1, 0.7, 0.3]

print(feature_vector[0])           # 0.5
print(feature_vector[-1])          # 0.3
print(feature_vector[2])           # 0.9

# Every slice below returns a NEW list, none of them touch the source.
first_half = feature_vector[:3]    # start omitted, so from the front
every_other = feature_vector[::2]  # step 2, positions 0, 2, 4
backwards = feature_vector[::-1]   # negative step walks end to start

print(first_half)                  # [0.5, 0.2, 0.9]
print(every_other)                 # [0.5, 0.9, 0.7]
print(backwards)                   # [0.3, 0.7, 0.1, 0.9, 0.2, 0.5]
print(feature_vector)              # [0.5, 0.2, 0.9, 0.1, 0.7, 0.3]
