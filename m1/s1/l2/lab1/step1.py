# A whole number with no decimal point -> integer.
type(64)    # <class 'int'>
# A number with a decimal point -> float.
type(0.01)  # <class 'float'>
# Negative whole number, still no decimal point -> integer.
type(-7)    # <class 'int'>
# Has a decimal point ('.0'), so it is a FLOAT even though it equals 2.
type(2.0)   # <class 'float'>
# Scientific notation always produces a float, 1e-2 means 0.01.
type(1e-2)  # <class 'float'>
# The rounding surprise: binary floats cannot hold 0.1 or 0.2 exactly.
0.1 + 0.2   # 0.30000000000000004
