# Lab 1: A Vendor's Columns and a Second Site's Area

From [Selection, and Why More Features Is Not Better](https://themadsaiyantist.com/curriculum/m3/s3/l2), Lesson 3.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `vendor_check.py` in this folder. Build the Theory's table, with its 100 noise columns, and the Theory's split into fit rows, validation rows and test rows. Treat the noise columns as a data vendor's offer.

Do this for 400, 800, 1,200 and 1,600 fit rows, each drawn from the fit rows with `sample(n=..., random_state=42)`:

- Fit the Theory's median-imputer pipeline on `area_sqm` and `distance_km`, once alone and once with all 100 vendor columns.
- Print the two validation R² values and their difference to three decimals.

Then say in a comment the number of rows from which the vendor's columns cost less than 0.05.

Then a second listing site sends each area in whole square feet, `np.round(10.7639 * area_sqm)`. On the fit rows that have an area, add it as `area_sqft`, and print:

- the rank of a column of ones beside both area columns
- the condition number of the same columns, in scientific notation with four decimals
- the correlation of the two area columns to six decimals

Fit price on both area columns on the twenty halves of the Theory's ten seeds, and print:

- the smallest and largest weight of each column
- the smallest and largest amount the pair adds per square meter
- the same range for area fitted alone

Say in a comment which column you would drop, and why.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python vendor_check.py
```
