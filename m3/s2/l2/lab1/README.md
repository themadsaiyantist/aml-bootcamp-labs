# Lab 1: Property Type, One Column per Type

From [Encoding Categorical Features](https://themadsaiyantist.com/curriculum/m3/s2/l2), Lesson 3.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `property_type.py`, load `listings.csv`, keep the listings that have an area, and split the table with `test_size=0.2` and `random_state=42`, as the Theory did.

Fit `LinearRegression` on `area_sqm` and `property_type` inside a `try`, and print the message. Fit a default `OneHotEncoder` on the training rows' `property_type`, and print its categories, its feature names and the type of what its `transform` returns.

Then use a dense encoder with pandas output. Show that every training row's type columns add up to 1, and print the column count and the rank of a design matrix that holds a column of ones, the areas and the type columns.

Finally, fit price on area and the type columns twice, with all three columns and with `drop="first"`. Then:

- Print both intercepts and the second model's weights.
- Check that the two models give the same test predictions.
- Print the test MAE and set it beside 87,952, the test MAE of area alone.
- Say in a comment what the second intercept is the price of.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
