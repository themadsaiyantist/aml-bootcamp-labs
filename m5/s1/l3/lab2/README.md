# Lab 2: Down, by Class, and Two Columns Over

From [Building the CNN - Beat Your MLP](https://themadsaiyantist.com/curriculum/m5/s1/l3), Lesson 5.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `shift_more.py`, load `fashion_cnn.pt` into `cnn()` and import `network` from `trained`. Print the two networks' accuracy on the test images rolled down by 1, 2, 3 and 4 pixels. Then compute the CNN's predictions on the test images in place and rolled two pixels right, through the ten batches of `test_loader` as the Theory did. Print the three classes whose accuracy falls most, each with its accuracy in place and moved.

Finally, cut the CNN at its body and move the test images eight pixels right with `slide`. Print three numbers:

- the mean difference between the moved images' maps and the maps in place, compared two columns over
- beside it, the same mean difference compared in place
- then the CNN's accuracy on those moved images

Say in a comment what eight pixels are in the body's columns and what the three numbers show.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
