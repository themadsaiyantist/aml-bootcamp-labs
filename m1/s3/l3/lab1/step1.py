# 'result' is local to 'area', it lives only during the call.
def area(width, height):     # both parameters are local
    result = width * height  # 'result' is a local variable
    return result

print(area(4, 5))            # 20
# print(result)  # NameError: name 'result' is not defined
total = 0                    # global

# WRONG: assigning 'total' inside marks it local for the whole function.
def add_wrong(x):            # tries to update the global
    total = total + x        # reads a local that has no value yet
    return total
# print(add_wrong(5))  # UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
# Python decided 'total' was local the moment it saw the assignment, before running a line.

# RIGHT: take the value in, return the new value, let the caller reassign.
def add_right(current, x):   # pure, touches no global
    return current + x

total = add_right(total, 5)  # the caller updates the global, in the open
print(total)                 # 5
