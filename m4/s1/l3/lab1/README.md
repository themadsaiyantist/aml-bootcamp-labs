# Lab 1: The Slope of the Houses' Loss

From [Derivatives and the Chain Rule - Computed by Hand](https://themadsaiyantist.com/curriculum/m4/s1/l3), Lesson 4.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `house_slope.py` in this folder, on the houses in `listings.csv` that have an area, 770 of them, under 3.1.3's `price = w * area` and its mean squared error.

Find the exact bottom with `np.linalg.lstsq` through the origin and print it to two decimals, with the loss at `w = 3000` and at the bottom. Print the change in the loss from one unit added to `w` and from one unit taken away, at 3,000, at the bottom and at 4,000, and say in a comment what the signs tell you at each.

Write `centered(f, w, h)` and print the centered difference of the loss at 3,000 for `h` at `1.0`, `1e-3` and `1e-8`. Then print the forward difference at `1e-3`, with `np.mean(area ** 2) * 1e-3` beside it. Say in a comment which two agree, why the `1e-8` line drifts and what the forward difference is off by.

Finally write the derivative of 3.1.3's raw residual score, `np.mean(price - w * area)`, by the rules. Print it beside the centered difference at 3,000 and at 6,000, and print the score itself at both. Say in a comment why 3.1.3's scan of that score returned its last candidate.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python house_slope.py
```
