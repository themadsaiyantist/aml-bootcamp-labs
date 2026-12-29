# Lab 2: Three Sizes and One Lake

From [Pretrained Models and the Weights API](https://themadsaiyantist.com/curriculum/m5/s2/l1), Lesson 5.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `tiles.py`, take EuroSAT's first image and run it through `weights.transforms` at crop and resize sizes of 64, 160 and 224, and for each print the side, the tensor's shape and its mean to four decimals. Say in a comment why the means barely move.

Then import from `sat` and run the ImageNet classifier in evaluation mode over all 2,700 validation tiles. Print:

- the three ImageNet classes it gives most often to the sea and lake tiles, with their counts
- the number of sea and lake tiles
- how many different ImageNet classes it uses across the 2,700

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
