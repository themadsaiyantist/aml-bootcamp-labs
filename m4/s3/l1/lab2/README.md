# Lab 2: Width 16 Against Width 64

From [From Neuron to Network - the MLP](https://themadsaiyantist.com/curriculum/m4/s3/l1), Lesson 4.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start `widths.py` by importing what it needs from `prep_net` and `train_loop`. For widths 16 and 64 in turn:

- Build `network(width)`. Print its parameters by name, shape and count, and their total.
- Run 500 epochs at 0.1. At epochs 1, 100 and 500, print both losses.
- Print the epoch of the lowest validation loss, that loss, and the ratio of the final validation loss to it to three decimals.
- Score the network on the validation rows in currency.
- Print, for the first validation listing, the representation's shape and how many of its values are zero.
- Print, across the fit rows, the smallest and largest share of rows on which a unit is positive, and the number of units never positive.

Say in a comment which width you would carry forward against the Theory's 32, and on which number.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
