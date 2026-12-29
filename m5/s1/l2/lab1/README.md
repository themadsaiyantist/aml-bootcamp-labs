# Lab 1: A Grid Pooled Two Ways, and Three Running Means

From [Pooling, BatchNorm and the Conv Block](https://themadsaiyantist.com/curriculum/m5/s1/l2), Lesson 5.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `pool_norm.py`, build the 6 by 6 grid `torch.arange(36.0).view(1, 1, 6, 6)` and print it pooled by `nn.MaxPool2d(2)` and by `nn.AvgPool2d(3)`. Then print the shape a 28 by 28 map takes through `nn.MaxPool2d(3)`. Say in a comment why every max-pooled value of this grid sits in a block's bottom right corner.

Seed 42 and build `nn.Conv2d(1, 4, kernel_size=3, padding=1)` and `nn.BatchNorm2d(4)`. Run the first three batches of `train_loader` through both under `torch.no_grad()`, keeping each batch's per-channel mean of the convolution's output, then stop. Print `num_batches_tracked` and the running mean to four decimals. Then compute the running mean by hand from the three batch means with BatchNorm's update, starting from zero, and print whether it matches.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
