# Lab 1: Position, Then Name

From [Arguments in Depth - Positional, Keyword, and Default](https://themadsaiyantist.com/curriculum/m1/s3/l2), Lesson 1.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Define `rate(distance, time)` that returns `distance / time`. Call it positionally as `rate(100, 4)`, then again with the arguments swapped as `rate(4, 100)`, and print both. Add a comment stating which call gives the intended speed and why Python raised no error for the other.

Then define `train(epochs, learning_rate, batch_size)` that returns its three values as a tuple. A tuple is values written in parentheses and separated by commas, handed back together as one value. Call it twice using **only keyword arguments**, writing the two calls in a different keyword order, and print both. Confirm in a comment that the order changed nothing.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
