# Lab 1: Derive New Columns From Raw Ones

From [Vectorized Operations](https://themadsaiyantist.com/curriculum/m2/s2/l3), Lesson 2.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start from these arrays, one value per listing:

```python
import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
area_sqm = np.array([72.5, 110.0, 64.0, 135.5, 98.0, 58.5])
year_built = np.array([2000, 2007, 1977, 2018, 1993, 1965])
predicted = np.array([300000, 470000, 280000, 500000, 410000, 270000])
```

- Compute the price per square meter twice: once with a Python loop over `zip(prices, area_sqm)` that builds a list, and once as one vectorized expression. Print whether the two are equal.
- Print the price per square meter rounded to whole numbers.
- Print each listing's age in 2026, and the decade it was built in, `2000` for 2007 and `1970` for 1977, computed with `//` and `*` rather than typed.
- Print the absolute error of each prediction and the squared error.
- Print the prices capped to the range `280000` to `500000`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
