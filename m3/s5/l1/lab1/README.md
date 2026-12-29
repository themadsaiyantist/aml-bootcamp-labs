# Lab 1: Comparables, and One Question About the Year

From [Decision Trees, and Why They Overfit, carrying the kNN exposure](https://themadsaiyantist.com/curriculum/m3/s5/l1), Lesson 3.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `comparables.py` in this folder, importing from `price_models.py`. A seller posts a 95.0 square meter Hillcrest townhouse built in 2004, 3.2 kilometers from the center, with 3 rooms, 2 bathrooms, energy rating C and condition good.

Fit the Theory's scaled kNN pipeline at `k=10` on the 2,400 training rows. Then print:

- its price for the listing, beside the mean price of the 10 training listings `kneighbors` finds
- among those 10, the smallest and largest area and build year
- how many of them share the seller's neighborhood, and how many its property type

Repeat with `fill()` in place of `fill_scale()`, and say in a comment which columns chose the raw neighbors.

Then fit a tree with `max_depth=1` on `year_built` alone, gaps included, on the training rows, and print its rule. After that:

- Print what it predicts for the training listings with no year.
- Check both leaf prices with pandas.
- Print the sum of squared residuals before and after its one question, in the Theory's format.
- Add a comment comparing that question with the Theory's first question.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python comparables.py
```
