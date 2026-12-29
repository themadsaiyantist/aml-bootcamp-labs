class Tensor:
    def __init__(self, shape, dtype):
        self.shape = shape
        self.dtype = dtype

    def __repr__(self):
        # '!r' adds the quotes
        return f"Tensor(shape={self.shape}, dtype={self.dtype!r})"

t = Tensor((3, 4), "float32")
print(t)        # Tensor(shape=(3, 4), dtype='float32')
print(repr(t))  # Tensor(shape=(3, 4), dtype='float32')
print([t, Tensor((2,), "int64")])
# [Tensor(shape=(3, 4), dtype='float32'), Tensor(shape=(2,), dtype='int64')]
class Buffer:
    def __init__(self):
        self._items = []         # internal, the underscore says 'hands off'

    def push(self, x):
        self._items.append(x)

    def pop(self):
        if not self._items:      # the invariant, enforced in ONE place
            raise IndexError("pop from empty buffer")
        return self._items.pop()

    def size(self):
        return len(self._items)  # derived on demand, never stored

    def __repr__(self):
        return f"Buffer({self._items!r})"

    def __str__(self):
        return f"buffer of {self.size()}"

buf = Buffer()
buf.push(10)
buf.push(20)

print(buf.size())                # 2
print(buf)                       # buffer of 2
print(repr(buf))                 # Buffer([10, 20])
print([buf])                     # [Buffer([10, 20])]
# 'print(buf)' took '__str__' because one exists. 'repr(buf)' took
# '__repr__' directly, and the LIST took '__repr__' too, because a
# container has no fallback and never asks for '__str__'.

print(buf.pop())                 # 20
print(buf.size())                # 1

try:
    Buffer().pop()               # a fresh, empty buffer
except IndexError as err:
    print("IndexError:", err)    # IndexError: pop from empty buffer
