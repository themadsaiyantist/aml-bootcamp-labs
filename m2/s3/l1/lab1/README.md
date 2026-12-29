# Lab 1: Three Records in One Order, and One Number From Two Vectors

From [Vectors and the Dot Product](https://themadsaiyantist.com/curriculum/m2/s3/l1), Lesson 2.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Three listing records arrive as dictionaries with their keys in different orders.

```python
records = [
    {"rooms": 4, "area_sqm": 120, "age": 5},
    {"age": 40, "rooms": 2, "area_sqm": 55},
    {"area_sqm": 95, "age": 12, "rooms": 3},
]
```

Build each record into a vector in the order `FEATURES = ["area_sqm", "rooms", "age"]` and print the three vectors. Then print what `np.array(list(records[1].values()))` builds, with a comment saying which feature landed in which slot.

With the weights `w = np.array([2500, 10000, -1500])`, compute the dot product of `w` with the first listing's vector three ways and print all three. Print `w * x` for the same listing, with a comment saying what it is instead. Finally, compute `w[:2] @ x` inside a `try`, catch the `ValueError` and print its message.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
