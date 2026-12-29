# Two defaulted parameters, both after the required one.
# 'size' required
def make_split(size, train_frac=0.8, shuffle=1):
    return (size, train_frac, shuffle)

print(make_split(1000))             # (1000, 0.8, 1)
print(make_split(1000, 0.7))        # (1000, 0.7, 1)
print(make_split(1000, shuffle=0))  # (1000, 0.8, 0)
print(make_split(1000, 0.7, 0))     # (1000, 0.7, 0)

# print(make_split(size=1000, 0.7))  # SyntaxError: positional argument follows keyword argument
# print(make_split(1000, size=1000))  # TypeError: make_split() got multiple values for argument 'size'
