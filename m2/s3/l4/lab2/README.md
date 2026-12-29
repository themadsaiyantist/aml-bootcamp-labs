# Lab 2: Price on Area and Rooms

From [Projection, Orthogonality and Least Squares](https://themadsaiyantist.com/curriculum/m2/s3/l4), Lesson 2.3.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Build the design matrix for the same five listings from a column of ones, the areas and the rooms. Fit it with `np.linalg.lstsq` and unpack all four values. Print the weights to four decimals, the rank and the sum of squared residuals.

Recompute the sum of squared residuals from the residual vector and confirm it matches the one `lstsq` returned. Then confirm the residual is orthogonal to every column. Solve the normal equations with `np.linalg.solve` and confirm they give the same weights.

Finally, predict the price of a listing with 90 square meters and 4 rooms, and add a comment saying what the rooms weight means for two listings of the same area.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
