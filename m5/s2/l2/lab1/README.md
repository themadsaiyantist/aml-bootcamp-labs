# Lab 1: Unfreezing One Stage

From [Freeze and Fine-Tune on EuroSAT](https://themadsaiyantist.com/curriculum/m5/s2/l2), Lesson 5.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `one_stage.py`, load ResNet-18 with its ImageNet weights, turn off the flag on every parameter except those of `layer4`, then give it a seeded `nn.Linear(512, 10)` head. Print how many parameters train, and say in a comment what that number is made of.

Put the model in evaluation mode, run one batch from `train_loader` through it and call `backward()` on the loss. Print three things:

- whether `layer3`'s last convolution received a gradient
- the shape of the gradient `layer4`'s first convolution received
- the first BatchNorm's batch count

Say in a comment why the count reads what it reads.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
