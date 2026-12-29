class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):                 # the base version, meant to be overridden
        return 0.0

class Square(Shape):
    def __init__(self, side):
        super().__init__("square")  # let the parent install 'self.name'
        self.side = side            # then add what this subclass carries

    def area(self):                 # OVERRIDE, a real calculation
        return self.side ** 2

sq = Square(4)
print(sq.name, sq.area())           # square 16

print(isinstance(sq, Square))       # True
print(isinstance(sq, Shape))        # True, the is-a link holds
print(type(sq) is Shape)            # False
# The last one asks a different question. 'isinstance' asks "is this a
# Shape or a kind of one", which a Square is. 'type(sq) is Shape' asks "is
# this exactly a Shape", which it is not, and never will be.
class Transform:
    def __init__(self, name):
        self.name = name
    def apply(self, x):
        return x
    def describe(self):
        return f"<Transform: {self.name}>"

class Scaler(Transform):
    def apply(self, x):  # overrides apply only
        return x / 100

class Logger(Transform):
    def describe(self):  # overrides describe only
        return f"[Logger named {self.name}]"

steps = [Transform("identity"), Scaler("minmax"), Logger("audit")]
for step in steps:
    print(step.describe(), step.apply(50))
# <Transform: identity> 50
# <Transform: minmax> 0.5
# [Logger named audit] 50
# Six answers from three classes. 'Scaler' supplied its own apply and
# inherited describe, 'Logger' did the opposite, and the plain 'Transform'
# supplied both. The loop never asks what type anything is.
