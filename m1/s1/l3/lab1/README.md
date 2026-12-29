# Lab 1: Names You May Write, and Names You May Not

From [Variables - Naming, Assignment, and Rebinding](https://themadsaiyantist.com/curriculum/m1/s1/l3), Lesson 1.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Covers the first half (Variable, Assignment, Identifier and Naming Rules).

In the REPL, bind three variables with descriptive names: a learning rate of `0.001`, a batch size of `32`, and a model name of `"transformer"`. Print each one. Then use `batch_size` inside an expression by printing `batch_size * 4`, to confirm that using a name stands in for the value it points at. Note that you never declared a single type.

Then decide, for each of these candidate names, whether it is a *legal* Python identifier, and say why for each illegal one: `n_epochs`, `2nd_model`, `learning_rate`, `model-name`, `_cache`, `for`, `Accuracy`. Finally, `import keyword` and use `keyword.kwlist` to confirm which one of those seven is a reserved word rather than merely badly formed.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
