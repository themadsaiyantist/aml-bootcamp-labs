# Lab 1: Pieces for Every Word

From [Hugging Face - Loading a Pretrained Encoder](https://themadsaiyantist.com/curriculum/m5/s4/l1), Lesson 5.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `pieces.py`, import `tokenizer` from `encoder.py` and `train`, `tokenize` and `vocab` from `text.py`. Take the 2,200 words of Lesson 5.3.1's vocabulary, with the two reserved entries left out, and tokenize each with BERT's tokenizer. Print how many words it keeps as one piece and how many it cuts. Then print the five words cut into the most pieces, with their pieces.

Then, over the 8,003 training queries, print:

- the total count of Lesson 5.3.1's word tokens
- the total count of WordPiece pieces, with no special tokens
- their ratio, to three decimals

Say in a comment why pieces outnumber words by so little.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
