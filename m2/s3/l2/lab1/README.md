# Lab 1: Build the Table, Then Price Every Row

From [Matrices and Matrix Multiplication](https://themadsaiyantist.com/curriculum/m2/s3/l2), Lesson 2.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Five listing records arrive with their keys in mixed orders.

```python
records = [
    {"rooms": 4, "area_sqm": 120, "age": 5},
    {"age": 40, "rooms": 2, "area_sqm": 55},
    {"area_sqm": 95, "age": 12, "rooms": 3},
    {"rooms": 3, "age": 20, "area_sqm": 80},
    {"area_sqm": 70, "rooms": 2, "age": 8},
]
```

Build them into a design matrix `X` in the order `FEATURES = ["area_sqm", "rooms", "age"]`, one row per record. Print:

- the matrix
- its shape
- the rooms column
- the shape of `X.T`
- whether `X.T` shares memory with `X`

With `w = np.array([2500, 10000, -1500])` and `b = 50000`, write the shape you expect for `X @ w + b` in a comment, then print the predictions and their shape. Compute the same predictions with a loop of dot products over the rows and print them too.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
