# Lab 1: Groups Without the Price

From [Interpreting Unsupervised Structure and Dimensionality Reduction](https://themadsaiyantist.com/curriculum/m3/s8/l3), Lesson 3.8.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `no_price_groups.py` in this folder, standardize the Theory's six columns and, separately, the five without the price, both median-filled.

Write a function that takes a table, k, `n_init` and `tol`. It returns the lowest agreement between seed 0's grouping and seeds 1 to 9, to three decimals. On the five columns, print:

- the function's result for k from 2 to 6, at the default single run and at `n_init=10` with `tol=1e-6`
- then the silhouette for k from 2 to 8 at those last settings and `random_state=42`

Choose k by a rule fixed before the loops run: the highest silhouette among the values of k whose ten-start agreement is at least 0.95. For the chosen k, print:

- the group sizes
- the count of negative silhouettes
- the agreement with the six-column grouping

Say in a comment why its silhouette cannot be set beside the six-column table's.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
