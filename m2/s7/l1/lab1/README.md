# Lab 1: Profile the Floor Area

From [Center, Spread, Shape and Correlation](https://themadsaiyantist.com/curriculum/m2/s7/l1), Lesson 2.7.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `describe_area.py` in this folder. Load `housing.csv` without its repeated rows and keep the `area_sqm` values that are present. Then print, in this order:

- how many values there are, their mean and median to one decimal place, and the share of them below the mean to two decimal places
- the mode of `year_built` as a list, with a comment saying how many values it holds and why
- the standard deviation of the areas from pandas, then from NumPy, then from NumPy again, made to print pandas' number
- the range and the IQR to one decimal place
- the skew before and after `np.log1p`, to two decimal places

Finally, repeat the count, mean, median, standard deviation, IQR and skew on the areas under 1,000 square meters. End with a comment naming the center and the spread you would report for the column, and why.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python describe_area.py
```
