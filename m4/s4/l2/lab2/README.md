# Lab 2: Patience for a Narrower Network

From [Dropout and Early Stopping](https://themadsaiyantist.com/curriculum/m4/s4/l2), Lesson 4.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `patience.py`, import what you need from `prep_net`, `train_loop`, `slice_loop` and `stopping`. Early-stop four width-128 networks on the slice at patience 50:

- `network(128)` alone
- the same layers with `nn.Dropout(0.5)` after the ReLU, built after `torch.manual_seed(42)`
- the plain one with weight decay 0.1
- the dropout one with weight decay 0.1

Print each one's dropout rate and weight decay, its stopping epoch, best epoch and best loss, and its validation loss after the restore.

Fit the setting with both tools for 3,000 epochs with `fit` and print the numbers the Theory's `measure` prints. Early-stop the same setting again at patience 100, 200 and 500, printing the patience and the three returned numbers. Say in a comment which setting and which patience you would carry forward, on which numbers, and what that patience cost in epochs.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
