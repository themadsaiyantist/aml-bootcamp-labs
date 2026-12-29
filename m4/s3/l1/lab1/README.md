# Lab 1: The Table Read Back, and a Collapse at Width 8

From [From Neuron to Network - the MLP](https://themadsaiyantist.com/curriculum/m4/s3/l1), Lesson 4.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start `width8.py` by importing what it needs from `prep_net` and `train_loop`. Then print, in this order:

- The first validation row's seven columns and price from the frame, beside its 18 numbers in `X_val`.
- Whether the fit rows' four standardized columns have a mean of zero within `1e-5`, and what their standard deviations are.
- The validation rows' four means and four standard deviations.
- The unique row sums of each of the three one-hot blocks on the validation rows.
- The validation target's shape, its first three values and its mean to three decimals.
- The validation rows' mean price in whole units.

Then, in order:

- Seed with 42 and build `nn.Sequential(nn.Linear(18, 8), nn.Linear(8, 1))`.
- Collapse it into one `nn.Linear(18, 1)`. Print whether the two agree on the validation rows within `atol=1e-5`, and their two parameter counts.
- Build `network(8)`. Print whether its two layers equal the stack's and whether it agrees with the collapsed layer.
- On the first four validation rows, print the hidden tensor's shape, how many of its values are negative, how many come out of the ReLU as zero, and the two models' four predictions.
- Finish with a fresh `network(8)` on the raw price and another on the scaled target, five epochs each at 0.1, printing the loss at every epoch.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
