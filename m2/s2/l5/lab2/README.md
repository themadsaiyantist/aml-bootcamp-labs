# Lab 2: Standardize, Center, Then Count the Gaps

From [Aggregation and the `axis` Argument](https://themadsaiyantist.com/curriculum/m2/s2/l5), Lesson 2.2.5 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Standardize these five listings' features, `area_sqm`, `rooms` and `age`, and print the result rounded to 3 places together with its rounded column means and standard deviations:

```python
import numpy as np

X5 = np.array([[110, 4, 18],
               [ 58, 2, 35],
               [205, 6,  3],
               [ 76, 3, 52],
               [ 40, 1, 90]])
```

Then center each listing's estimates in `est5` on that listing's own mean, keeping the collapsed dimension, and print the rounded row means of the result.

Last, take the price column `[276, 340, np.nan, 450, 318, np.nan, 289]`:

- Count the missing values.
- Print the plain mean and the `nan`-skipping mean.
- Print the standard deviation of the known prices with `ddof=0` and with `ddof=1`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
