# Lab 1: Two Listings and the Gap Between Them

From [Distance and Norms](https://themadsaiyantist.com/curriculum/m2/s3/l3), Lesson 2.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Two listings are described by `area_sqm`, `rooms` and `age`: `p = np.array([70, 3, 10])` and `q = np.array([72, 4, 12])`. Compute their Euclidean distance three ways:

- from the formula, with `**`, `.sum()` and `np.sqrt`
- as the square root of the difference dotted with itself
- with `np.linalg.norm`

Then show that swapping `p` and `q` changes nothing. Compute their L1 distance. Compute the unit vector pointing from `q` to `p` and print it rounded to 3 places, then print its norm rounded to 10 places.

Then take four listings from a standardized table, `Z = np.array([[1, 2, 2], [0, 0, 0], [-2, 1, 2], [3, 0, -4]])`. Print each listing's distance from the average listing. Then print what `np.linalg.norm(Z)` returns without an axis, with a comment saying what that number is.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
