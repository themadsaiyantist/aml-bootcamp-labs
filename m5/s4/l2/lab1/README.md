# Lab 1: A Schedule Stepped per Epoch

From [Fine-Tuning the Encoder With Your Own Loop](https://themadsaiyantist.com/curriculum/m5/s4/l2), Lesson 5.4.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `per_epoch.py`:

- Build the network, an AdamW at 3e-4 over both halves, and the fourth subtitle's `LambdaLR` with the same `warmup_decay`, `STEPS` and `WARMUP`.
- Train one epoch with `train_epoch` given no scheduler, then call `scheduler.step()` once, the way Lesson 4.3.4's `StepLR` was stepped once per epoch.
- Print the rate before the epoch, then the training loss, the validation accuracy, the rate after the step and `scheduler.last_epoch`.
- Say in a comment how this epoch compares with the scheduled run's first epoch, how many epochs this warmup would take to reach the peak, and what one change fixes it.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
