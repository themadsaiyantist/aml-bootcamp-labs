# Lab 1: The Loop on Size and Price

From [k-means Clustering](https://themadsaiyantist.com/curriculum/m3/s8/l1), Lesson 3.8.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `size_loop.py` in this folder, load `listings.csv` and build `S` from four columns: the size columns `area_sqm`, `rooms` and `bathrooms`, and the `price`. Fill them with their medians and standardize them, as the lesson built `Z`.

Fit `KMeans(n_clusters=3, random_state=42)` on `S` once with no target and once with `listings["price"]` passed as the target, and print whether every listing got the same label from both.

Write two functions: `assign(S, centers)`, which returns each listing's nearest center, and `move(S, labels, k)`, which returns the mean of each cluster's listings. Starting from the listings at positions 0, 1 and 2, alternate the two until an assignment changes no listing, recording the inertia after every move. Print:

- The number of rounds, the last assignment counted.
- The first and last inertia recorded, to one decimal.
- Whether no inertia rose above the one before it.
- Each cluster's size.

Finally fit `KMeans` from the same three listings with `n_init=1`, once at its default `tol` of 1e-4 and once with `tol=1e-6`. For each, print on one line:

- The inertia rounded to one decimal.
- `n_iter_`.
- How many listings it labels as your loop does.
- Whether its centers are the means of its own clusters.

End with a comment saying which fit stopped where your loop stopped, and why the other did not.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
