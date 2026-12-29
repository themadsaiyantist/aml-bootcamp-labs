# Lab 1: One Neuron Is Logistic Regression

From [Classification - Logits and Cross-Entropy](https://themadsaiyantist.com/curriculum/m4/s3/l2), Lesson 4.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `neuron_start.py`, import the table and the labels from `sold_prep`, seed with 42 and build `nn.Linear(19, 1)`, one neuron on the 19 columns and nothing after it. Print the shapes of its weight and bias, then its first three weights and its bias to four decimals. Compute its logits for the validation rows under `no_grad`. Print the first four and their probabilities through `torch.sigmoid`, then print whether `torch.sigmoid` and `1 / (1 + exp(-z))` agree on them under `torch.allclose`. Print the smallest and largest probability to three decimals beside how many listings the untrained neuron calls sold, counted on the logits.

Then print:

- the start loss under `nn.BCEWithLogitsLoss` beside the formula written out by hand, to four decimals
- the number the loss returns when handed the probabilities
- the AUC of the untrained neuron's probabilities, to three decimals

Catch and print the refusal of an `int64` label and of a `(n,)` label. Say in a closing comment why this model is Lesson 3.4.1's logistic regression and what the loss is in that lesson's words.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
