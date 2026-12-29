# Lab 1: A House by the Square Meter, and by One Price

From [Loss Functions - What You Are Actually Minimizing](https://themadsaiyantist.com/curriculum/m3/s1/l3), Lesson 3.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `house_loss.py` in this folder, on the houses in `listings.csv` that have an area.

Scan the price per square meter `w` of `price = w * area` from 0 to 6,000 in steps of 1 under mean squared error. Then:

- Print the best `w`, its loss and the exact answer from `np.linalg.lstsq` through the origin, to two decimals.
- Draw the loss curve with a dashed vertical line at the best `w`, and save it as `house_loss.png`.
- Print how many lines the Axes holds, how many points the curve drew and the `w` at its lowest drawn point.

Then scan one price for every house, 0 to 1,500,000 in steps of 1,000, under mean squared error.

- Print the best candidate, the houses' mean price and the constant `lstsq` finds on a column of ones.
- Confirm that the loss at the best candidate equals the houses' variance plus the squared distance from the candidate to their mean.
- Print the share of the constant's loss carried by the 1 in 100 houses the mean misses most.
- Print the constant's loss itself, with a comment comparing it with the line's.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python house_loss.py
```
