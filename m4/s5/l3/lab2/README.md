# Lab 2: A Sneaker Moved Down, and Sixteen Filters

From [Where MLPs Fail - the Case for Convolution](https://themadsaiyantist.com/curriculum/m4/s5/l3), Lesson 4.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `sneaker_filters.py`, import `network` from `trained` and the test set and loader from `fashion`. Then:

- Take test image 9, a sneaker. Print the class and probability the network gives it moved down by 0 to 3 pixels.
- Over all 10,000 test images moved down by 3, print the accuracy on Sandal, Sneaker and Ankle boot, in place and moved.
- Print how many of the moved sneakers land in each predicted class.
- Seed 42 and build `nn.Conv2d(1, 16, kernel_size=5)`. Print it, its parameters by name, shape and count, and the shape of its output on the sneaker.
- Compute filter 3's output at row 12, column 9 by hand and print it beside the layer's.
- Move the sneaker down by 2. Print whether the moved maps equal the maps in place moved down, first on the rows both hold and then over the whole height.
- Print whether the sneaker lights anything in its first two or its last two rows.
- Finish with one line per image of 28, 56 and 112 pixels a side: the side, the weights of a 128-unit first layer on it, this convolution's parameters and the convolution's multiplications per image. Say in a comment what the last three columns show.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
