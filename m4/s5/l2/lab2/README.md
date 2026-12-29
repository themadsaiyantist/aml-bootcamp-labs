# Lab 2: Thirty-Two Hidden Units, Read on the Validation Images

From [MLP on Images - Flatten and Train](https://themadsaiyantist.com/curriculum/m4/s5/l2), Lesson 4.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `narrow.py`, train `nn.Sequential(nn.Flatten(), nn.Linear(784, 32), nn.ReLU(), nn.Linear(32, 10))`, built after `torch.manual_seed(42)`, with `optim.Adam` at 0.001 for five epochs through `train_epoch`. Print its parameter count first, and then for each epoch the epoch, the training loss and the validation accuracy. Then run it once over the 10,000 validation images in evaluation mode under `torch.no_grad()`, keeping the logits and the labels as two tensors. From those two tensors print:

- the validation accuracy
- each class's count of images and accuracy
- the four largest cells off the confusion matrix's diagonal
- the class it calls most often, with its number of calls

Leave the test images alone. Say in a comment what the 32 units cost and bought against the 128-unit network and the linear model.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
