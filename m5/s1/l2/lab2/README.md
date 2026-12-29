# Lab 2: Three Blocks, and a Block That Never Trained

From [Pooling, BatchNorm and the Conv Block](https://themadsaiyantist.com/curriculum/m5/s1/l2), Lesson 5.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `block_check.py`, seed 42 and build a fresh `conv_block(1, 8)` from `blocks.py`. Put it in evaluation mode and print whether its BatchNorm's output on the first validation image is its convolution's output divided by `sqrt(1 + eps)`. Say in a comment what a BatchNorm that has never seen a training batch does in evaluation mode.

Then seed 42 and build a body of three blocks, 1 to 8, 8 to 16 and 16 to 32 channels. Trace one batch from `train_loader` through it, printing each block's output shape, parameter count and buffer count. Stack the first 127 validation images. In training mode, run validation image 0 through the body twice, once in a batch of images 0 to 63 and once in a batch of image 0 with images 64 to 126. Print the largest difference between its two outputs. Switch to evaluation mode and print whether the two now agree, and what the first block's `num_batches_tracked` reads.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
