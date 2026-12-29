# Lab 1: Five Layers on a Color Shape, and a Strided Sum

From [The Convolution](https://themadsaiyantist.com/curriculum/m5/s1/l1), Lesson 5.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `shapes.py`, write `out_size(n, k, s=1, p=0)`. On a black `(1, 3, 32, 32)` image, build `nn.Conv2d(3, 16, ...)` with each of these kernel, stride and padding settings: 5, 1, 2, then 3, 2, 1, then 7, 2, 3, then 4, 2, 1, then 5, 3, 0. For each, print the three settings, the formula's side, the side the layer returns, the weight's shape and the parameter count.

Then build a three-channel image from the ankle boot, `train_full[0][0]`. Its channels are:

- the boot
- the boot mirrored left to right with `flip(2)`
- the boot transposed with `transpose(1, 2)`

Join them with `torch.cat` into one `(1, 3, 28, 28)` batch. Seed 42 and build `nn.Conv2d(3, 4, kernel_size=3, stride=2, padding=1)`. Print the output's shape, then compute filter 2's output at row 5, column 6 by hand:

- work out which input rows and columns that position reads
- print the three per-channel sums
- print their total with the bias, beside the layer's value

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
