# Lab 2: Three Values of k, Read From Their Curves

From [Bias, Variance, Capacity and Learning Curves](https://themadsaiyantist.com/curriculum/m3/s6/l1), Lesson 3.6.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `knn_curves.py`. Draw learning curves for the scaled kNN at `k` of 1, 10 and 100 on the Theory's slices of the fit rows. Put one panel per `k` in a figure of one row of three panels sharing the y axis, and save it as `knn_curves.png`. Print each panel's title and both lines' values from the figure.

Then build the validation line of `k=100` again on the fit rows in reverse order. Say in comments, for each `k`:

- whether its lines met
- whether its validation line is still falling
- what each says about buying more rows

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python knn_curves.py
```
