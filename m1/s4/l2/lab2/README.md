# Lab 2: Unpack, Swap, and Return Several Values

From [Tuples, Immutability, and Unpacking](https://themadsaiyantist.com/curriculum/m1/s4/l2), Lesson 1.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `pair = (5.1, 3.5)`, unpack it into `sepal_length` and `sepal_width` and print both. Given `scores = (0.9, 0.8, 0.7, 0.6)`, use starred unpacking to bind `best` to the first and `others` to the rest, print both, and print `type(others)` to show what the starred name produced.

Then swap `low = 1` and `high = 9` with multiple assignment and print them afterwards.

Finally write `min_max_mean(values)` that returns the minimum, maximum and mean as one tuple. Call it on `[3.0, 1.0, 4.0, 1.0, 5.0]`, unpack the result into three names, and print them. Then call it again without unpacking, print the whole result and its `len`, and add a comment stating how many values the function actually returned.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
