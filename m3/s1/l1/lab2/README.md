# Lab 2: Price on Area and Construction Year

From [Installing scikit-learn, and What a Model Actually Is](https://themadsaiyantist.com/curriculum/m3/s1/l1), Lesson 3.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `area_year.py`, fit price on two features, `area_sqm` and `year_built`. First try it on every listing inside a `try`, printing only the first line of the message. Then drop the listings missing either column, print how many remain, fit, and print the two weights and the intercept in whole currency units.

Check the fit against `np.linalg.lstsq` on a design matrix of a column of ones, the areas and the years, and print the result of the comparison. Add a comment saying what listing the intercept would be the price of. Then price two new listings from one DataFrame, 95.0 square meters built in 1985 and 140.0 square meters built in 2018. Build the same two listings with their columns in the order `year_built`, `area_sqm`. Print the message `predict` raises for them, then price them again by selecting the fitted columns.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
