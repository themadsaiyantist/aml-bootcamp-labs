# Lab 2: Repair a Residual Table, Then Scale a Feature Table

From [Broadcasting](https://themadsaiyantist.com/curriculum/m2/s2/l4), Lesson 2.2.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A model's predictions for the same five listings arrive as a column:

```python
import numpy as np

pred = np.array([[290], [345], [210], [455], [300]])
price5 = np.array([276, 340, 205, 450, 318])
```

Do these in order:

- Compute `pred - price5`, print its shape and its mean, and explain in a comment why it holds 25 numbers.
- Compute the residuals correctly two ways, printing each result's shape: once by flattening `pred` with `ravel`, and once by giving `price5` a column shape with `np.newaxis`.
- End with an `assert` that would stop the script if the flattened residuals were not shaped like `price5`.

Then scale this table of five listings, `area_sqm`, `rooms` and `age`, with the documented ranges 20 to 220 square meters, 1 to 6 rooms and 0 to 100 years:

```python
import numpy as np

X5 = np.array([[110, 4, 18],
               [ 58, 2, 35],
               [205, 6,  3],
               [ 76, 3, 52],
               [ 40, 1, 90]])
```

Print the scaled table. Then scale the single listing `[230, 5, 8]` with the same ranges. Say in a comment which value left the range 0 to 1, and why nothing warned.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
