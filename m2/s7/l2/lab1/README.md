# Lab 1: Draw and Count the Floor Area

From [Matplotlib and Seaborn - Statistical and Multivariate Views](https://themadsaiyantist.com/curriculum/m2/s7/l2), Lesson 2.7.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `area_charts.py` in this folder, loading the table without its repeated rows.

Build an 8 by 5 inch Figure and Axes, then:

- Draw a histogram of `area_sqm` with its gaps left in and 20 bins.
- Label both axes and give the chart a title.
- Save it as `area_hist.png` at 150 dots per inch with the margin trimmed.
- Print how many areas the bars add up to, how many rows the table has, and how many of the 20 bars have any height.

Draw a 20-bin histogram of the areas under 1,000 square meters and save it as `area_hist_bulk.png`. Print the bar heights as a list of whole numbers.

Draw a seaborn box plot of `area_sqm` per `condition`, ordered poor, fair, good, excellent, and save it as `area_by_condition.png`. Print how many points each box drew beyond its whiskers, then the points of the `fair` box.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python area_charts.py
```
