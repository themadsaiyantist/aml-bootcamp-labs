# Lab 1: A Shared Default, a Per-Instance Override, and the Leak Between Them

From [Instance vs Class Data, Representation, and Encapsulation](https://themadsaiyantist.com/curriculum/m1/s8/l2), Lesson 1.8.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define a class `Layer` with a class attribute `activation = "relu"` and an instance attribute `units` set in `__init__`. Create two layers and print that both see the default. Change the default on the *class* and show both reflect it. Then set `activation` on one instance and print all three values: the two instances and the class. Say in a comment why the other instance is unaffected.

Then write a class `Dataset` that *wrongly* declares `tags = []` in the class body. Append through one instance and print the other's `tags` to show the leak. Rewrite the class with `self.tags = []` in `__init__` and repeat the same two lines. Add a comment naming which of the two operations, assignment or mutation, produced each behavior.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
