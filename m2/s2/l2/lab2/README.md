# Lab 2: Filter, Count and Repair With Masks

From [Indexing, Slicing, Boolean Masking and the Copy-on-Write Model](https://themadsaiyantist.com/curriculum/m2/s2/l2), Lesson 2.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start from these three arrays, one value per listing:

```python
import numpy as np

prices = np.array([310000, 455000, 289000, 520000, 398000, 265000])
rooms = np.array([3, 4, 2, 5, 4, 2])
age = np.array([26, 19, 49, -1, 33, 61])
```

Print how many listings cost more than `400000` and what share of all listings that is. Print the prices of listings that have at least 4 rooms and are under 30 years old. Then print the prices of listings that cost less than `280000` or are older than 50.

Repair the age of `-1`, a listing still being built, to `0` with one assignment through a mask, and print `age`.

With `np.where`, label each listing `"new"` if it is under 20 years old and `"established"` otherwise, and print the labels. Finally, print the positions of the listings that cost more than `400000`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
