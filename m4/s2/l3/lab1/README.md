# Lab 1: Checks for a Rooms Model

From [Train and Validation Discipline, and the Loss Curve](https://themadsaiyantist.com/curriculum/m4/s2/l3), Lesson 4.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `rooms_checks.py`, price the listings by their room count, all 3,000 of them, since no listing lacks one. Work in this order:

- Split them as `prep.py` splits the listings with an area, both calls with `random_state=42`, and print the three sizes.
- Standardize the room counts with the fit rows' mean and standard deviation, as `(n, 1)` float32 tensors against `(n, 1)` prices. Print the two numbers, the fit and validation shapes, and the validation rows' standardized mean and standard deviation.
- Print the fit rows' mean price beside the baseline it gives, then the validation prices' variance.
- Seed and create the neuron. Score the validation rows once with a graph and once under both switches. Print whether each result requires a gradient and whether the two are equal, then the switched loss beside its ratio to the baseline.
- Fit a pair for 500 epochs at 0.1: the first fit row with the fewest rooms and the first with the most. Print the two room counts and prices, `mean(z ** 2)` of the pair, the loss at the end and the two predictions.
- Finish by fitting the first eight fit rows for 500 epochs and printing the loop's loss beside least squares' floor for those rows.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
