# Lab 1: Splitting on Spaces

From [Text as Tensors - Tokens and Embeddings](https://themadsaiyantist.com/curriculum/m5/s3/l1), Lesson 5.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `spaces.py`, build a second vocabulary from the training queries with `text.lower().split()` as the tokenizer, kept as a `Counter`. Print:

- its size, counting the two reserved entries, beside the size of `text.py`'s vocabulary
- the first eight of its entries that start with `card`
- how many of its entries start with `card`

Then, for each tokenizer with its own vocabulary, print:

- the number of tokens in the validation queries
- how many of those tokens the vocabulary lacks
- how many validation queries hold at least one such token
- how many training queries run past `MAX_LEN`

Say in a comment what splitting on spaces costs, and why its truncation count is lower.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
