# Lab 2: A Counter, an Accumulator, and the Call Underneath

From [Classes, Objects, and Methods](https://themadsaiyantist.com/curriculum/m1/s8/l1), Lesson 1.8.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define a class `Counter` with an `__init__` setting `value = 0`, an `increment()` method adding one, and a `reset()` method setting it back to zero. Create two counters, increment them a different number of times each, and print both values. Write the explicit desugared form of one `increment()` call in a comment.

Then define `Accumulator` holding a `total` and a `count`. Give it an `add(value)` method that updates both, and a `mean()` method returning `total / count`, or `0.0` when nothing has been added. Print the mean before adding anything → feed it four numbers → print `total`, `count` and the mean.

Add a comment naming which of the four methods you wrote return a value and which mutate their instance, and say how a caller can tell the two apart without reading the body.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
