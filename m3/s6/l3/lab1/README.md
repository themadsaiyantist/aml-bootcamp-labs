# Lab 1: Comparables, Chosen on Folds

From [Hyperparameter Search](https://themadsaiyantist.com/curriculum/m3/s6/l3), Lesson 3.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `knn_search.py` in this folder, importing from `price_models.py`. Lesson 3.5.1 chose kNN's `k` on one validation set, and this time the folds choose it.

Build that lesson's scaled kNN pipeline, `make_prep(fill_scale())` before a `KNeighborsRegressor`, and print the name of its `n_neighbors` setting as the pipeline lists it. Search `k` over 1, 2, 5, 10, 20, 50 and 100 with the lesson's folds on the 2,400 training rows. Print the candidates as a table of `k`, mean, standard deviation and rank, sorted by rank, then the winner and its `best_score_`.

Prove that `best_score_` is the mean `cross_val_score` gives the winning pipeline on the same folds. Show that the refitted model kept all 2,400 training rows, and score the test rows once. End with a comment comparing the folds' `k` with Lesson 3.5.1's and saying what the margins between the first three mean.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python knn_search.py
```
