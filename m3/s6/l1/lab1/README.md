# Lab 1: Thirty Refits at Five Values of k

From [Bias, Variance, Capacity and Learning Curves](https://themadsaiyantist.com/curriculum/m3/s6/l1), Lesson 3.6.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `knn_refits.py` in this folder, importing from `price_models.py`. Draw the Theory's 30 bootstrap samples with the same generator and seed. Refit Lesson 3.5.1's scaled kNN pipeline, `make_pipeline(make_prep(fill_scale()), KNeighborsRegressor(n_neighbors=k))`, on every sample at `k` of 5, 10, 20, 50 and 100, and predict the validation rows after each fit.

For each `k`, print in one list, all in whole units:

- the spread
- the averaged prediction's MAE
- one refit's MAE
- the lowest and highest price the refits give the first validation listing

Say in comments:

- which way capacity runs with `k`
- which value carries the most variance and which the most bias
- at which `k` one refit misses least

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python knn_refits.py
```
