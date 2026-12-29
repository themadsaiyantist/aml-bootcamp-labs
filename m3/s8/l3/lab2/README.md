# Lab 2: Which Components Price a Listing

From [Interpreting Unsupervised Structure and Dimensionality Reduction](https://themadsaiyantist.com/curriculum/m3/s8/l3), Lesson 3.8.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `component_prices.py`, split the five numeric columns other than the price, with the price, as the Theory did, test rows first. Then cut the 2,400 training rows into the Theory's five folds.

Fit the median imputer, the scaler and `PCA()` as one pipeline on the training rows. Print the loadings with the column names, and each component's share of the variance.

Then go fold by fold with Lesson 3.6.2's `split`, in this order:

- Fit the same three steps on the fold's fit rows.
- Turn the fold's fit and validation rows into scores.
- Fit `LinearRegression` on each component's score column alone, and on all five score columns.
- Score each fit on the fold's validation rows.

Print the six mean R² values over the folds, the five components alone and then all five.

Back on all 2,400 training rows, fit `LinearRegression` on each component's scores alone and on all five. Print both sets of weights in whole units and check that they match.

Last, print the share of the variance the first one to five components keep. End with a comment saying which components a rule keeping 90 percent of the variance keeps, and which the price needs.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
