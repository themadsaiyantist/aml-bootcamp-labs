# Lab 1: Two Points, and Proving They Are Two

From [Classes, Objects, and Methods](https://themadsaiyantist.com/curriculum/m1/s8/l1), Lesson 1.8.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define a class `Point` whose `__init__` takes `x` and `y` and stores them as attributes. Create two distinct points and print each one's coordinates.

Then prove they are two separate objects built from one class:

- compare them with `is`
- print the `type` of one
- reassign one point's `x`, then print both `x` values again

Finally, add an attribute to one point after construction by assigning a dotted name that did not exist, print it, and add a comment saying what reading that same name on the other point would do.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
