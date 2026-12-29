# Lab 2: Four Pixels of Padding, Trained and Tested

From [Data Augmentation](https://themadsaiyantist.com/curriculum/m5/s1/l4), Lesson 5.1.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `wide_train.py`, build a training set that crops with `padding=4`:

- a FashionMNIST dataset over the training files with that transform
- a `Subset` of it on `train_set.indices`
- a loader of 64 shuffled by its own generator seeded 42

Print whether validation image 0 reads the same twice and whether the new set's indices equal `train_set`'s.

Train `cnn()` on it for three epochs with Adam at 0.001, keeping the best epoch by validation accuracy. Print each epoch's training loss and validation accuracy, then the best. Load `fashion_cnn_aug.pt` and print both networks' accuracy on the test images rolled right by 2, 4 and 6 pixels. Say in a comment what the wider padding bought and what it cost against the two-pixel crop.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
