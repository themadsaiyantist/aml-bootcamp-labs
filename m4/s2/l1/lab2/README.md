# Lab 2: Four Rates, a Missing Line, and a Three-Room Listing

From [One Neuron - Fit by Hand](https://themadsaiyantist.com/curriculum/m4/s2/l1), Lesson 4.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Write `rooms_rates.py` on the standardized rooms of Lab 1, in these steps:

1. Write `descend(lr, epochs, clear=True)`. It runs the five-step loop from zero and returns `w`, `b` and the list of every epoch's loss as Python floats. It skips the fifth step when `clear` is `False`.
2. Run it for 20 epochs at 0.01, 0.1, 0.5 and 1.0. Print one line per rate under a header, holding the loss at epochs 1, 2, 10 and 20 and `w` after the last epoch in whole units. Say in a comment which rate crawls, which fits, which lands in one step and which stands still.
3. Run it at 0.1 for 20 epochs with `clear=False`. Print the loss at epochs 1, 2, 5, 10, 15 and 20, then `w` and what `w.grad` holds at the end. Say in a comment why the losses bounce.
4. Run the clearing loop at 0.1 for 100 epochs and read the fit back: the weight per room and the intercept on the raw room count, both in whole units, and the price of a three-room listing through the kept statistics.
5. Fit `LinearRegression` on `rooms` and print its weight, its intercept and its prediction for the same listing, to confirm all three.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
