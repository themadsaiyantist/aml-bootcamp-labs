# Lab 2: Year Built, Price and the Spearman Matrix

From [Matplotlib and Seaborn - Statistical and Multivariate Views](https://themadsaiyantist.com/curriculum/m2/s7/l2), Lesson 2.7.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `price_views.py` in this folder, loading the table without its repeated rows.

Build one figure of two Axes side by side with `plt.subplots(1, 2, figsize=(16, 6))` and print the shape of the array of Axes.

- On the left, draw a seaborn scatter with `year_built` on the x axis and `price` on the y axis. Color it by `neighborhood`, the neighborhoods in alphabetical order, at `alpha=0.6`, on a log price axis.
- On the right, check that `coolwarm` is a colormap name, then draw the Spearman matrix of the four numeric columns as an annotated heatmap on the fixed scale.

Save the figure as `price_views.png`.

Then print, in this order:

- The number of points the scatter drew, its legend labels and its y scale.
- The heatmap's annotations and its color limits.
- How many Axes the figure holds, with a comment on why that is not two.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python price_views.py
```
