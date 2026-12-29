# The first three on two integers stay integer.
print(17 + 5)   # 22, int
print(17 - 5)   # 12, int
print(17 * 5)   # 85, int
# The three division operators, and note the type differences.
print(17 / 5)   # 3.4, float, '/' ALWAYS returns a float
print(17 // 5)  # 3, int, floor division rounds down
print(17 % 5)   # 2, int, the remainder: 17 = 5*3 + 2
# The power operator, an int here because the exponent is not negative.
print(2 ** 5)   # 32, int
# '>=' is "greater than or equal".
print(0.95 >= 0.9)       # True
# '!=' is "not equal".
print(64 != 32)          # True
# '<' is STRICTLY less than, so equal values give False.
print(0.5 < 0.5)         # False
# '==' compares VALUE across types, so 5 equals 5.0.
print(5 == 5.0)          # True
# Float trap: 0.1 + 0.2 is stored as 0.30000000000000004, so this is False.
print(0.1 + 0.2 == 0.3)  # False
