# Lab 1: Too Low, Too High

From [Offline Gains and Online Reality](https://themadsaiyantist.com/curriculum/m3/s7/l2), Lesson 3.7.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `price_sides.py` in this folder, importing from `price_models.py`. Two teams each read one side of the line:

- The sellers' team watches the listings priced more than 10 percent below their price. A seller who took such a suggestion would lose money.
- The listings team watches the listings priced more than 10 percent above their price. Those can sit unsold.

Fit the Theory's three models once on the training rows. For each one, print its test MAE in whole units beside an array of three counts: the test listings it prices more than 10 percent too low, within 10 percent, and more than 10 percent too high. Then print how the three counts move from the linear pipeline to the forest and from the linear pipeline to boosting. Say in a comment what the forest's lower MAE did to each side.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python price_sides.py
```
