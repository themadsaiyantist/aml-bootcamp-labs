pair = (5.1, 3.5)

# Two names, two items, matched by position.
sepal_length, sepal_width = pair
print(sepal_length, sepal_width)  # 5.1 3.5

scores = (0.9, 0.8, 0.7, 0.6)

# 'best' takes one item, '*others' collects everything left.
best, *others = scores
print(best, others)               # 0.9 [0.8, 0.7, 0.6]
print(type(others))               # <class 'list'>

low = 1
high = 9

# The right side is built first, so no temporary is needed.
low, high = high, low
print(low, high)                  # 9 1
# Returns ONE tuple of three summary values.
def min_max_mean(values):
    lowest = values[0]    # seed with the first value
    highest = values[0]
    total = 0
    for v in values:      # one pass finds all three
        if v < lowest:
            lowest = v
        if v > highest:
            highest = v
        total += v        # accumulate for the mean
    # the tuple (min, max, mean)
    return lowest, highest, total / len(values)

lo, hi, avg = min_max_mean([3.0, 1.0, 4.0, 1.0, 5.0])
print(lo, hi, avg)        # 1.0 5.0 2.8

whole = min_max_mean([3.0, 1.0, 4.0, 1.0, 5.0])
print(whole, len(whole))  # (1.0, 5.0, 2.8) 3
# The function returned ONE value, a 3-tuple. Unpacking is a choice at the call
# site, not something the function did.
