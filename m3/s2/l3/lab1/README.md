# Lab 1: The Year's Gaps and the Rating's Gaps

From [Pipelines, ColumnTransformer and Leakage-Safe Imputation](https://themadsaiyantist.com/curriculum/m3/s2/l3), Lesson 3.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `fill_check.py`, load `listings.csv`, keep the Theory's nine feature columns, and split them with `price` using `test_size=0.2` and `random_state=42`.

Fit a `SimpleImputer` with the median strategy and pandas output on the training rows' `year_built` alone. Print three medians: what the imputer learned, the median year of every row and the median year of the test rows. Fill the test rows' years and print how many gaps the column holds before and after the fill. Add a comment saying which of the three medians filled the test rows, and why two of them printing the same value does not make them interchangeable.

Then fit a `SimpleImputer` with the most-frequent strategy, an indicator and pandas output on the training rows' `energy_rating`. Print the output's column names, the rating it learned and how many training rows its indicator marks. Finally print the median construction year of the training listings with a rating and of those without one, and say in a comment what the indicator keeps that the fill erases.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
