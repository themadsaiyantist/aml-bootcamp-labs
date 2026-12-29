# Lab 2: The Nearest Listing, Before and After Scaling

From [Distance and Norms](https://themadsaiyantist.com/curriculum/m2/s3/l3), Lesson 2.3.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A buyer wants a listing like `query = np.array([100, 2])`, 100 square meters with 2 rooms, from this table of `area_sqm` and `rooms`.

```python
import numpy as np

L = np.array([[96, 5], [110, 2], [130, 3], [75, 2], [102, 6], [90, 3]])
```

- Print the distance from the query to every listing, rounded to 2 places, and the nearest listing.
- Build the pairwise distance table of the six listings and print it rounded to 1 place. Confirm in code that its diagonal is all zeros and that it is symmetric.
- Then standardize the table, scale the query on the table's scale, and print the distances and the nearest listing again. Add a comment saying why the answer changed.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
