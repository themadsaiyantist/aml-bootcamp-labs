# Lab 1: A Wider Crop, and Every Class Mirrored

From [Data Augmentation](https://themadsaiyantist.com/curriculum/m5/s1/l4), Lesson 5.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `crop_wide.py`, build `transforms.Compose([transforms.RandomCrop(28, padding=4), transforms.ToTensor()])` and a FashionMNIST training dataset that reads through it. Write `place(x, dy, dx, pad)` and `offset(read, pad)` for a padding of `pad`. Seed 42, then print the placement of ten reads of image 0 and its label. Say in a comment how many placements this crop can draw and how far each read can move the boot.

Then load `fashion_cnn.pt` into `cnn()`. For all ten classes in label order, print its accuracy on the test images in place and mirrored with `flip(3)`. Compute both in evaluation mode, through the ten batches of `test_loader`. Say in a comment which classes a mirror leaves within two points and which it breaks.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
