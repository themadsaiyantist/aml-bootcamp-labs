# Lab 2: Four Clusters in Listing Units

From [k-means Clustering](https://themadsaiyantist.com/curriculum/m3/s8/l1), Lesson 3.8.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `four_clusters.py`, load `listings.csv` and keep the lesson's six columns in `cols`.

Show `KMeans(n_clusters=4, random_state=42)` refusing the raw columns by printing the first line of its message. Then build the lesson's pipeline with `KMeans(n_clusters=4, random_state=42, n_init=10, tol=1e-6)` as its last step. Fit it on the raw columns with `fit_predict`, and print how many listings each cluster holds and the inertia rounded to one decimal.

Print the four centers in listing units, the price in whole units and the other columns to one decimal. Check that every center is the mean of its cluster's filled values. Count each cluster's listings by `condition` with `pd.crosstab`.

Then take the table the pipeline's first two steps return. Check its one-cluster inertia against 3,000 times its number of columns. Print each `n_init=10` fit's inertia for k from 1 to 6 as a share of the one-cluster inertia, to three decimals.

Finally fit the pipeline again without its scaler, at the same k, and print each cluster's lowest and highest price and its size. End with a comment saying what the `condition` counts tell you about the scaled clusters, and what the unscaled clusters describe.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
