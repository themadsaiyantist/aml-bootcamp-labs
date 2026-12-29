class Layer:
    activation = "relu"            # CLASS attribute, one shared copy

    def __init__(self, units):
        self.units = units         # INSTANCE attribute, one per object

a = Layer(64)
b = Layer(128)
print(a.activation, b.activation)  # relu relu

Layer.activation = "tanh"          # changed ON THE CLASS, so everyone sees it
print(a.activation, b.activation)  # tanh tanh

a.activation = "sigmoid"           # assigning THROUGH an instance
# sigmoid tanh tanh
print(a.activation, b.activation, Layer.activation)
# 'b' is unaffected because the assignment through 'a' did not touch the shared value
# at all. It created a NEW instance attribute on 'a' which now hides the
# class attribute for 'a' alone, and while it lasts, lookups stop there.
class Dataset:
    tags = []          # WRONG: one list, shared by every instance

x = Dataset()
y = Dataset()
x.tags.append("clean")
print(y.tags)          # ['clean']

class Dataset:         # FIXED: a fresh list per object
    def __init__(self):
        self.tags = []

x = Dataset()
y = Dataset()
x.tags.append("clean")
print(x.tags, y.tags)  # ['clean'] []
# Assignment shadows, mutating a shared object leaks. 'a.activation = ...'
# above was an assignment, so it created an attribute on 'a' and nothing
# leaked. '.append(...)' here is a mutation of the one shared list, so there
# was no new copy to save 'y', and it saw the change.
