# Lab 2: An Object That Describes Itself, and One That Protects Itself

From [Instance vs Class Data, Representation, and Encapsulation](https://themadsaiyantist.com/curriculum/m1/s8/l2), Lesson 1.8.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define a class `Tensor` holding `shape` (a tuple) and `dtype` (a string) with a `__repr__` returning something like `Tensor(shape=(3, 4), dtype='float32')`. Print one directly, print `repr()` of it, and print a list holding two of them.

Then define `Buffer`, which hides an internal list `_items` and exposes `push(x)`, `pop()` (which raises on empty), and `size()`. Give it both a `__repr__` showing the contents and a `__str__` giving a friendly one-line summary.

Push two values, then print `buf`, `repr(buf)` and `[buf]` one after another. Add a comment stating which of the three used `__str__` and which used `__repr__`. Finish by calling `pop()` on a fresh empty `Buffer` inside a `try` and printing the error.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
