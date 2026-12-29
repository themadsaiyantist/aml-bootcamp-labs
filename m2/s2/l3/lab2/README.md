# Lab 2: Transform a Column Safely, Then Update Prices in Place

From [Vectorized Operations](https://themadsaiyantist.com/curriculum/m2/s2/l3), Lesson 2.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start from these arrays:

```python
import numpy as np

days_on_market = np.array([12, 0, 45, 3, 0, 30])
prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
```

- Take `np.log` of `days_on_market` and print the result.
- Print how many of its values are not finite, without counting by eye.
- Then apply `np.log1p` instead, and print the result and the same count.

Next, a price index says every price rose by 3 percent.

- Keep a view of the last three prices called `recent`.
- Try `prices *= 1.03` inside a `try`, catch the error as a `TypeError` and print its message.
- Then make it work in place on a float copy of the prices called `updated`, and keep a view of its last three values.
- Print `updated`, the view, and `recent`, each after the update.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
