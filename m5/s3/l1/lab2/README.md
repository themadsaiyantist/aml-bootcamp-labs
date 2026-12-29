# Lab 2: A Pad That Learns

From [Text as Tensors - Tokens and Embeddings](https://themadsaiyantist.com/curriculum/m5/s3/l1), Lesson 5.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `learned_pad.py`, write `LearnedPad`. It is the bag with its table built as `nn.Embedding(len(vocab), dim)`, with no `padding_idx`. It keeps the same masked mean, dividing by the count of real tokens. Train it the way the sixth subtitle's `fit` trains: reseed `order` and the weights with 42, then train at dimension 64 with Adam at 0.01 for ten epochs. Keep a copy of the pad row before the first epoch.

Print the validation accuracy, and the pad row's length before and after training. Then serve every validation query alone at its own length, as `served_alone` did, and print that accuracy and how many answers differ from the padded ones. Say in a comment why answers change although the mean divides by the real count.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
