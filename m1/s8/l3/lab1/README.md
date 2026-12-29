# Lab 1: A Specialized Shape, Then One Call Over Three Types

From [Inheritance, Overriding, and Composition](https://themadsaiyantist.com/curriculum/m1/s8/l3), Lesson 1.8.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define a superclass `Shape` whose `__init__` stores a `name` and whose `area()` returns `0.0`. Define a subclass `Square` that adds a `side`, calls the parent's initializer, and overrides `area()` to return `side ** 2`. Create a `Square` and print its name and area. Then print three checks: `isinstance` against `Square`, `isinstance` against `Shape`, and `type(sq) is Shape`. Add a comment saying why the last one differs from the other two.

Then build a list holding a plain `Transform`, a `Scaler` that overrides `apply` only, and a `Logger` that overrides `describe` only. Loop over the list calling both methods on each element and print the results. Add a comment stating which class each of the six answers came from.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
