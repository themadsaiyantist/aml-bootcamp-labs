class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):  # mutates: changes this instance and returns nothing
        self.value += 1

    def reset(self):
        self.value = 0

a = Counter()
b = Counter()
a.increment()
a.increment()
a.increment()
b.increment()
print(a.value, b.value)   # 3 1

# a.increment()  IS  Counter.increment(a)
# The dotted form is sugar. The object before the dot is handed to the
# method as its first argument, which is the parameter named 'self'.
class Accumulator:
    def __init__(self):
        self.total = 0
        self.count = 0

    def add(self, value):                # mutates both attributes
        self.total += value
        self.count += 1

    def mean(self):                      # returns a derived value, changes nothing
        if self.count == 0:              # an empty accumulator has no meaningful mean
            return 0.0
        return self.total / self.count

acc = Accumulator()
print(acc.mean())                        # 0.0

for v in [10, 20, 30, 40]:
    acc.add(v)

print(acc.total, acc.count, acc.mean())  # 100 4 25.0
# 'mean' RETURNS a derived value, 'increment', 'reset' and 'add' MUTATE.
# From the outside the tell here is the return value: all three mutating
# methods hand back None, so 'print(a.increment())' shows None.
