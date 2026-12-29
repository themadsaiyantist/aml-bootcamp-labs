# Position decides which value is distance and which is time.
def rate(distance, time):  # position 1 = distance, position 2 = time
    return distance / time

print(rate(100, 4))        # 25.0
print(rate(4, 100))        # 0.04
# Both calls are valid syntax, only the second is wrong, so Python cannot object.
# Three parameters, named at every call.
# returns the three as a tuple
def train(epochs, learning_rate, batch_size):
    return (epochs, learning_rate, batch_size)

# named in declared order
a = train(epochs=50, learning_rate=0.01, batch_size=32)
# named, deliberately shuffled
b = train(batch_size=32, epochs=50, learning_rate=0.01)
print(a)  # (50, 0.01, 32)
print(b)  # (50, 0.01, 32)
# Keyword order does not affect binding, the names do all the work.
