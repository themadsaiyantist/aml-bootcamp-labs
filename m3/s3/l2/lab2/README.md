# Lab 2: How Many of the Vendor's Columns to Keep

From [Selection, and Why More Features Is Not Better](https://themadsaiyantist.com/curriculum/m3/s3/l2), Lesson 3.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `vendor_select.py`, on the Theory's table and split. The team has 800 listings to fit on, `sample(n=800, random_state=42)` of the fit rows, and the Theory's 600 validation rows to choose with.

Work in this order:

- Build the Theory's pipeline of preparation, `SelectKBest(f_regression, k=k)` and `LinearRegression`. The preparation passes the vendor's 100 columns through untouched, with Lesson 3.2.3's `remainder="passthrough"`.
- Fit the pipeline on the Theory's nine features and the vendor columns. For `k` of 10, 20, 30, 40, 60, 80, 100 and 126, print the validation R² and how many vendor columns the selector kept.
- Choose `k` by the Theory's rule. Print the vendor columns the chosen pipeline kept with their scores, and the Theory's columns it dropped with theirs.
- Fit the chosen pipeline on the 800 listings and the validation rows together, and score the test rows once.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python vendor_select.py
```
