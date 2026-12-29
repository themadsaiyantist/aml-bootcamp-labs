# Lab 1: Dropout at 0.3 and 0.7

From [Dropout and Early Stopping](https://themadsaiyantist.com/curriculum/m4/s4/l2), Lesson 4.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `dropout_rates.py`, import what you need from `prep_net`, `train_loop` and `slice_loop`. Seed with 42, then build `nn.Dropout(0.3)`. Print its output on `torch.ones(10)` twice in training mode and once in evaluation mode. Then print `1 / (1 - p)` for 0.3 and for 0.7, rounded to four places.

For `p` 0.3 and then 0.7:

- Seed with 42, build the lesson's dropout network with that `p`, and print whether its parameters equal `network(512)`'s.
- Fit it on the slice for 3,000 epochs with `fit` and print the numbers the Theory's `measure` prints.
- Print the slice's loss and the validation loss in evaluation mode.
- Print three validation losses in training mode under `torch.no_grad()`.

Say in a comment how the four rates, 0.3 and 0.7 beside the Theory's 0.2 and 0.5, rank on the lowest validation loss and on the end.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
