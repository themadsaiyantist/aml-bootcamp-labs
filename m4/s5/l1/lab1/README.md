# Lab 1: The Test Images, Read as Tensors

From [torchvision and Image Tensors](https://themadsaiyantist.com/curriculum/m4/s5/l1), Lesson 4.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `test_tensors.py`, import `test_set` from `fashion.py`. Then, in this order:

- Print torchvision's version beside the number of test images.
- Print the number of test images in each class with `torch.bincount`.
- Print the first eight test labels as a tensor and as a list of class names.
- Read the first test image. Print what the read returns and its length, then the image's shape, dtype, smallest and largest value, then the label's type, value and class name.
- Take the raw grid of the same image and print its shape, dtype and largest value.
- Print row 14 from column 10 to column 15 of the raw grid and of the image.

Then prove `ToTensor`'s arithmetic for the whole test set at once:

- Stack all 10,000 images into one tensor with `torch.stack`, and print its shape and dtype.
- Print whether the stack equals the raw grids divided by 255 with a channel dimension added.

Finish with the size in bytes of the four test files in `data/FashionMNIST/raw`, and the bytes the test set's raw grids take in memory.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
