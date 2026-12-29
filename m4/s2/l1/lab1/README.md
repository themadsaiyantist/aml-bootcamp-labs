# Lab 1: Rooms, Standardized and Fitted by Hand

From [One Neuron - Fit by Hand](https://themadsaiyantist.com/curriculum/m4/s2/l1), Lesson 4.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Write `rooms_fit.py` in these steps:

1. Load `listings.csv` and build float32 tensors of every listing's `rooms` and `price`. That is all 3,000 rows, since no listing lacks a room count. Print the rooms tensor's shape and dtype.
2. Run the five-step loop on the raw room count from `w = 0, b = 0` at a learning rate of 0.1 for 10 epochs. Print every epoch's number, its loss as `.4e` and `w` in whole units with a thousands separator.
3. Print the one-step rate for this input, `1 / (2 * mean(rooms ** 2))`, to four decimals. Say in a comment what the ten lines show and how the rate explains it.
4. Standardize the rooms with their mean and standard deviation kept as tensors, `correction=0`, and print both rounded.
5. Run the same loop on the standardized rooms for 100 epochs, printing the loss and both parameters in whole units every tenth epoch.
6. Check the two parameters against `np.linalg.lstsq` on a column of ones beside the standardized rooms, with `np.allclose` at `rtol=1e-4`.
7. Print least squares' mean squared error as `.4e`, to compare with the loop's last loss.
8. Read the weight back per room to two decimals.
9. Print `b` beside the mean price, both in whole units.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
