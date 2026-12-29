class Point:
    def __init__(self, x, y):
        self.x = x  # stored ON the instance, so it outlives '__init__'
        self.y = y

p = Point(1, 2)
q = Point(5, 9)

print(p.x, p.y)     # 1 2
print(q.x, q.y)     # 5 9

print(p is q)       # False, two separate objects
print(type(p))      # <class '__main__.Point'>

p.x = 100
print(p.x, q.x)     # 100 5
p.shuffled = True  # a NEW attribute, created by assigning a dotted name
print(p.shuffled)  # True
# 'q.shuffled' would raise AttributeError. The attribute belongs to 'p'
# alone, which is exactly why every attribute an instance is meant to have
# belongs in '__init__', where every instance gets it.
