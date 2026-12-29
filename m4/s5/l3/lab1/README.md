# Lab 1: The Linear Model, Read by Column and Moved

From [Where MLPs Fail - the Case for Convolution](https://themadsaiyantist.com/curriculum/m4/s5/l3), Lesson 4.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `linear_moved.py`, import `linear` from `trained` and the test set and loader from `fashion`. Then:

- Print the shapes of the linear model's weight and bias.
- Take test image 2, and print its true class and the class the model predicts.
- Compute its Trouser logit (class index 1) by hand, from row 1 of the weight and bias 1, and print it beside the model's own.
- Print the row and column of the largest of the 784 Trouser weights, with its value.
- Draw one order from `torch.randperm(784)` with a generator seeded 7, and reorder the weight's columns and every test image's pixels by it. Print the reordered model's accuracy on the reordered images, beside the saved model's on them.
- Print the saved model's accuracy on the test images moved right by 0, 1, 2, 4 and 8 pixels, moved down by 1, 2 and 4, and moved right by 2 with black filled in.
- Print the class the saved model predicts for test image 2 moved right by 0 to 3 pixels.
- Say in a comment which of the two models falls further at two pixels, and what they share.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
