# Lab 1: Where the Parameters Sit, and a Third Shortcut

From [Pretrained Models and the Weights API](https://themadsaiyantist.com/curriculum/m5/s2/l1), Lesson 5.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `stages.py`, load ResNet-18 with its ImageNet weights. For `conv1`, each of the four stages and `fc`, print three things: the name, the parameter count, and its share of the 11,689,512 as a percentage to one decimal. Import `BasicBlock` from `torchvision.models.resnet`, then count the network's `BasicBlock` modules and its `nn.Conv2d` modules. Say in a comment why the two counts give 20 convolutions for 18 layers. Print the parameter count of `layer2`'s downsample.

Then, in evaluation mode and seeded 42, compute `layer3[0]`'s output by hand for a `(1, 128, 20, 20)` input. Compute its path and its shortcut through `downsample`. Print the two shapes, and whether the ReLU of their sum matches the block's output within `1e-5`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
