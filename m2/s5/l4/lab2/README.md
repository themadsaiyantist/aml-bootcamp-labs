# Lab 2: Outliers, Then a Table Ready to Hand Over

From [Duplicates, Tidy Structure, Outliers and Range Validation](https://themadsaiyantist.com/curriculum/m2/s5/l4), Lesson 2.5.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Load `housing.csv` and remove its exact repeats.

(a) Compute the IQR fences of `area_sqm`, print them rounded to two decimals, and print how many areas the fences flag and how many `|z| > 3` flags.

(b) Add a `price_outlier` column that marks prices outside their IQR fences. Then cap `area_sqm` at its fences and print how many values the cap changes, counted so that no missing area is included.

(c) Rename `area_sqm` to `area_m2`. Sort by neighborhood A to Z and by price high to low, with missing prices last. Reset the index. Print the first five rows of `neighborhood`, `price`, `area_m2` and `price_outlier`, then the first three labels and the last one.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
