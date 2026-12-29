# Lab 2: Weight Decay on the 128-Unit Network

From [Overfitting on Purpose - Capacity and Weight Decay](https://themadsaiyantist.com/curriculum/m4/s4/l1), Lesson 4.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `decay_128.py`:

1. Check the decayed step on `network(128)`. Build `optim.SGD` at 0.1 with a decay of 0.01 and take one step on the slice. Print whether every parameter is within `allclose` of `(1 - lr * wd) * p - lr * grad`, computed from copies taken before the step.
2. Print the seeded network's weight norm.
3. For decays of 0, 0.001, 0.01, 0.1 and 1.0, fit `network(128)` on the slice for 3,000 epochs at 0.1 and print the decay, the three numbers, the weight norm and the last two validation losses.
4. Say in a comment which decay you would carry forward for this width and on which column, and how it compares with the Theory's 512-unit network at the same decay.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
