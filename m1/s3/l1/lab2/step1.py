# Prints the sum, hands back nothing.
def add_print(a, b):  # two parameters
    print(a + b)      # shows the value, no 'return'

# Returns the sum, shows nothing on its own.
def add_return(a, b):
    return a + b      # hands the value back to the caller

p = add_print(4, 6)   # PRINTS 10, but 'p' gets None (no return)
r = add_return(4, 6)  # returns 10 into 'r', prints nothing yet
print(p)              # None
print(r)              # 10
# 'p' is None because a function with no 'return' yields None.
# Single-purpose helper: the ONLY place the multiplication is written.
def weighted_score(score, weight):    # both inputs needed
    return score * weight             # return the weighted value

# Composes two calls to the helper above.
def final_grade(midterm, final):      # higher-level function
    m = weighted_score(midterm, 0.4)  # 70 * 0.4 = 28.0
    f = weighted_score(final, 0.6)    # 90 * 0.6 = 54.0
    return m + f                      # combine and hand back

print(final_grade(70, 90))            # 82.0
