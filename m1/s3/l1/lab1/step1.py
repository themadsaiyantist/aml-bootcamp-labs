# Define the converter, it RETURNS, never prints.
def to_celsius(fahrenheit):           # 'fahrenheit' is the parameter
    return (fahrenheit - 32) * 5 / 9  # hand the computed value back

boiling = to_celsius(212)             # store the returned value
freezing = to_celsius(32)             # call again, store again
print(boiling)                        # 100.0
print(freezing)                       # 0.0
