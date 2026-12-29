# Lab 1: Slice a Listing Table, and Catch a Slice Writing Back

From [Indexing, Slicing, Boolean Masking and the Copy-on-Write Model](https://themadsaiyantist.com/curriculum/m2/s2/l2), Lesson 2.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start from these two arrays:

```python
import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
X = np.array([
    [72.5, 3, 26],
    [110.0, 4, 19],
    [64.0, 2, 49],
    [135.5, 5, 8],
    [98.0, 4, 33],
    [58.5, 2, 61],
])
```

Print each of these:

- the last listing's price, with a negative index
- the first three prices, with a slice
- every listing's room count
- the `area_sqm` and `rooms` of listings 2 and 3 as one 2 by 2 block

Hold out listings 0 and 5 as a test set with one list of positions applied to both arrays, and print the test rows and their prices.

Then, in this order:

- Take `rooms_col = X[:, 1]` and set its first element to `10`.
- Print `X[0]`, then print whether `rooms_col` and `X` share memory.
- Rebuild the table and repeat the edit on `X[:, 1].copy()` instead.
- Print `X[0]` and the same check again.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
