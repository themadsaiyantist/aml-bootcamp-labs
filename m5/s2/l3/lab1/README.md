# Lab 1: Four Groups, the Stem Frozen

From [Unfreezing, Careful Learning Rates and Error Analysis](https://themadsaiyantist.com/curriculum/m5/s2/l3), Lesson 5.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `four_groups.py`, build the warm network from `ladder.py` and turn off the flag on the stem's and `layer1`'s parameters. Build one optimizer with four groups: `layer2` at 1e-5, `layer3` at 3e-5, `layer4` at 1e-4 and the head at 1e-3. Print each group's number of tensors and its rate, and train for one epoch with `run`. Say in a comment how the result and the watched tensors compare with the three-group run's first epoch.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
