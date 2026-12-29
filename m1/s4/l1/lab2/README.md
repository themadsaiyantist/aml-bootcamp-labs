# Lab 2: Mutate a Prediction Log, and Keep the Original

From [Lists - Ordered, Mutable Collections](https://themadsaiyantist.com/curriculum/m1/s4/l1), Lesson 1.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start with `predictions = [0.91, 0.12, 0.45, 0.78, 0.33, 0.66]`.

Mutate it in place and print the list after each step: append `0.5`, insert `0.0` at the front, and remove the value `0.12`. Then report how many predictions remain with `len`.

Now build `ranked`, a new list of the same values sorted from highest to lowest, in a way that leaves `predictions` in its current order. Take a separate copy of `predictions` and pop the last item off that copy. Print the popped value, the copy's new length, and `predictions` itself, to prove neither the ranking nor the pop reached the original.

Finally, given an index `i` that you set to `9`, print `predictions[i]` only when that position actually exists, and print a clear message when it does not.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
