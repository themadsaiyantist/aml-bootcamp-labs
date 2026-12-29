# Lab 2: A Field of Eleven, and Two Filters at Once

From [The Convolution](https://themadsaiyantist.com/curriculum/m5/s1/l1), Lesson 5.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `fields.py`, build `nn.Sequential(nn.Conv2d(1, 1, 5, padding=2), nn.Conv2d(1, 1, 3, stride=2, padding=1), nn.Conv2d(1, 1, 3, padding=1))` after `torch.manual_seed(42)`. Measure its receptive field at row 7, column 7 of its output, with the subtitle's gradient method. Print the output's shape and the rows and columns. Say in a comment what the formula predicts and why.

Then train a layer of two filters at once, `nn.Conv2d(1, 2, kernel_size=3, bias=False)` after `torch.manual_seed(42)`, on the first 512 images of `train_set`. Its target is the maps two filters write on those images: the vertical edge filter and the horizontal one, `vertical.transpose(2, 3)`. Stack the two filters into one `(2, 1, 3, 3)` weight with `torch.cat`, so the target has two channels. Train for 1,000 steps with `nn.MSELoss` and Adam at 0.05. Print:

- the loss at steps 0, 100 and the last step
- both learned grids
- whether the weight matches the stacked filters within 0.01

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
