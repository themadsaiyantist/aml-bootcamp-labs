# A two-item coordinate tuple.
coord = (4, 9)

# A ONE-item tuple needs the trailing comma, or it is just an int.
single = (42,)
print(type(single))  # <class 'tuple'>

# A heterogeneous record: each position has a distinct meaning.
sample = ("versicolor", 6.4, True)
print(sample[0])     # versicolor
print(sample[-1])    # True
print(len(sample))   # 3
config = (10, 0.01, 32)

# config[0] = 99      # TypeError: 'tuple' object does not support item assignment
# config.append(64)   # AttributeError: 'tuple' object has no attribute 'append'

# Build a NEW tuple rather than mutating, and bind it to a new name.
config2 = config + (64,)  # '+' concatenates into a fresh tuple
print(config)             # (10, 0.01, 32)
print(config2)            # (10, 0.01, 32, 64)

# Shallow immutability: the tuple's slots are fixed, the list inside is not.
mixed = ("a", [1, 2])
mixed[1].append(3)        # allowed, nothing about the tuple changed
print(mixed)              # ('a', [1, 2, 3])
# The two commented lines try to change the slots themselves. This line
# leaves slot 1 pointing at the same list and changes the list instead.
