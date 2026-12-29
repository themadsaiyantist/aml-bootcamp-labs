# Lab 2: The Validation Images, Drawn, Normalized and Counted

From [torchvision and Image Tensors](https://themadsaiyantist.com/curriculum/m4/s5/l1), Lesson 4.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `val_check.py`, take the first batch of the validation loader from `fashion.py`. Then, in this order:

- Print the shapes and dtypes of its images and labels, and its first ten labels.
- Draw those ten images on a 2 by 5 grid of Axes, each titled with its class name and with its frame hidden.
- Save the figure as `val_first10.png`.
- Print how many images the ten Axes hold, and the first five titles.

Then normalize the batch:

- Compute the mean and standard deviation of the fit images' pixels from their raw grids in float64, and print both to four decimals.
- Normalize the validation batch with them, rounded to four decimals, through `transforms.Normalize`.
- Print the batch's mean and standard deviation before and after, to four decimals, then the normalized batch's smallest and largest value.

Finish by walking the validation loader once. Count the batches and the images, and add up each batch's class counts. Then print:

- the number of batches
- the size of the last one
- the images seen
- the ten counts
- whether the counts equal the validation labels counted straight from `train_full.targets` at `val_set.indices`

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
